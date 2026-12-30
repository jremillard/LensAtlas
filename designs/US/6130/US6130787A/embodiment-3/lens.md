# Gradient-glass camera lens, f/2.8, embodiment 3

- lens: US6130787A/embodiment-3
- source: US6130787A
- example: Embodiment 3
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.8
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for an image sensor, made of two cemented lenses of gradient glass with weakly curved
outer faces. From Olympus.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12 | 0.8544 | gradient 1 |  |
| 2 | infinity | 12.9411 | gradient 2 | stop |
| 3 | -12 | 2.682 | air |  |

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
| f | focal length |  | 4.8 | mm | 0.0192 | printed | Embodiment 3 |
| bf | paraxial image distance |  | 2.682 | mm | 0.01 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index at the d line and Abbe numbers and partial dispersions for N0 and N1.
  The rows for the F line and the C line are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
