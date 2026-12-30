# Small camera lens with one gradient-glass lens, embodiment 14

- lens: US5973850A/embodiment-14
- source: US5973850A
- example: Embodiment 14
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.8
- half_field_deg: 27.5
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
- Half field: 27.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2577 | 0.75 | 1.83400/37.17 |  |
| 2 | 1.5259 | 0.4 | air |  |
| 3 | infinity | 0.2525 | air | stop |
| 4 | -11.0756 | 5.8515 | gradient 1 |  |
| 5 | -3.1807 | 0.1 | air |  |
| 6 | 5.8102 | 1.4245 | 1.83481/42.72 |  |
| 7 | 4.2325 | 1.3322 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1903 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.3647E-02 | 3.7226E-04 | 8.7315E-05 |
| 1 | 0.4861 | 1.66011 | -1.3314E-02 | 3.7226E-04 | 8.7315E-05 |
| 1 | 0.6563 | 1.64567 | -1.379E-02 | 3.7226E-04 | 8.7315E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | heading of embodiment 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
