# Wide-angle objective with gradient glass and a diffractive surface, embodiment 23

- lens: US5999327A/embodiment-23
- source: US5999327A
- example: Embodiment 23
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.8
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a small electronic camera. One of its lenses is made of gradient glass, which
corrects the color error of the front lens. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.7 degrees.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | infinity | 4.674 | gradient 1 |  |
| 3 | -3.7203 | 1.9817 | air |  |
| 4 | 7000 | 0.001 | 1000/-3.45 | asphere |
| 5 | infinity | 0.5 | 1.45851/66.75 |  |
| 6 | infinity | 0.75 | 1.53172/48.91 |  |
| 7 | infinity | 0.003374763 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.1097E-05 | 5.0147E-06 | -3.0443E-07 | -1.3365E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.4314E-02 | -7.4587E-04 | 3.4977E-04 |
| 1 | 0.4358 | 1.71757 | -1.4899E-02 | -7.4587E-04 | 3.4977E-04 |
| 1 | 0.4861 | 1.7098 | -1.4636E-02 | -7.4587E-04 | 3.4977E-04 |
| 1 | 0.6563 | 1.6958 | -1.4176E-02 | -7.4587E-04 | 3.4977E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.05 | printed | heading of embodiment 23 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is a diffractive surface, printed as a thin layer with the index 1000 and the Abbe
  number -3.45. The list of aspheric terms does not name the surface. They are given to surface 4,
  whose radius differs from that of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
