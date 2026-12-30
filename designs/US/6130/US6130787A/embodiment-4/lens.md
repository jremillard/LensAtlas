# Gradient-glass camera lens, f/2.8, embodiment 4

- lens: US6130787A/embodiment-4
- source: US6130787A
- example: Embodiment 4
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 4.0
- f_number: 2.8
- half_field_deg: 30.95
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens without any curved face, for an image sensor that is cemented to its last face. It is
made of two cemented rods of gradient glass. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5779 | gradient 1 |  |
| 2 | infinity | 19.0416 | gradient 2 | stop |
| 3 | infinity | 0 | air |  |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.66 | 1E-02 |
| 1 | 0.4861 | 1.67228 | 1.00141E-02 |
| 1 | 0.6563 | 1.654861 | 9.9941E-03 |
| 2 | 0.5876 | 1.7 | -1E-02 |
| 2 | 0.4861 | 1.712337 | -1.00141E-02 |
| 2 | 0.6563 | 1.694837 | -9.9941E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index at the d line and Abbe numbers and partial dispersions for N0 and N1.
  The rows for the F line and the C line are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
