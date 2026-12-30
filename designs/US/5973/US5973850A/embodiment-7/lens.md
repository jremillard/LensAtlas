# Small camera lens with one gradient-glass lens, embodiment 7

- lens: US5973850A/embodiment-7
- source: US5973850A
- example: Embodiment 7
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.8
- half_field_deg: 33.35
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.35 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4539 | 0.6 | 1.84666/23.78 |  |
| 2 | infinity | 0.05 | air |  |
| 3 | 1.5195 | 0.4 | 1.69680/55.53 |  |
| 4 | 1.0326 | 0.4303 | air |  |
| 5 | infinity | 0.02 | air |  |
| 6 | -2.8717 | 4.8255 | gradient 1 |  |
| 7 | -3.2719 | 0.8283 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -3.8291E-02 | -8.1824E-05 | -1.53E-05 |
| 1 | 0.4861 | 1.71089 | -3.8198E-02 | -8.1824E-05 | -1.53E-05 |
| 1 | 0.6563 | 1.69533 | -3.8331E-02 | -8.1824E-05 | -1.53E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | heading of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it on the front surface of the gradient lens, as a thin sheet cemented
  there.
- The table was read by an AI from the text of the patent and traced before it was taken.
