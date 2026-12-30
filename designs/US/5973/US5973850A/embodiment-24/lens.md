# Small camera lens with one gradient-glass lens, embodiment 24

- lens: US5973850A/embodiment-24
- source: US5973850A
- example: Embodiment 24
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.8
- half_field_deg: 29.25
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for a video or phone camera. One of its lenses has a gradient: its index falls from the
axis to the edge and does part of the focusing. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.25 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | stop |
| 2 | 21.741 | 1.1 | 1.72916/54.68 |  |
| 3 | -5.6428 | 0.5703 | air |  |
| 4 | -1.7834 | 4.2486 | gradient 1 |  |
| 5 | -3.5184 | 0.2 | air |  |
| 6 | 5.0043 | 3.0412 | 1.61800/63.39 |  |
| 7 | 8.7136 | 0.7 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1899 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -1.0965E-02 | 1.2297E-04 | 6.2864E-05 |
| 1 | 0.4861 | 1.81077 | -1.0721E-02 | 1.2297E-04 | 6.2864E-05 |
| 1 | 0.6563 | 1.79538 | -1.107E-02 | 1.2297E-04 | 6.2864E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | heading of embodiment 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
