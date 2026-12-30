# Small camera lens with one gradient-glass lens, embodiment 43

- lens: US5973850A/embodiment-43
- source: US5973850A
- example: Embodiment 43
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.8
- half_field_deg: 25.25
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.25 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.9783 | 0.8 | 1.74100/52.65 |  |
| 2 | -3.5855 | 0.4932 | air |  |
| 3 | infinity | 0.4 | air | stop |
| 4 | -1.7848 | 7.7391 | gradient 1 |  |
| 5 | -3.9369 | 3.1567 | air |  |
| 6 | infinity | 0.75 | 1.48749/70.21 |  |
| 7 | infinity | 1.1906 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -1.3899E-02 | 2.1744E-04 | 3.2896E-05 |
| 1 | 0.4861 | 1.60894 | -1.376E-02 | 2.1744E-04 | 3.2896E-05 |
| 1 | 0.6563 | 1.59617 | -1.3959E-02 | 2.1744E-04 | 3.2896E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | heading of embodiment 43 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
