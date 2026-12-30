# Reading lens for a scanner with a diffractive plate, 54.1 mm, f/4.5, embodiment 9

- lens: US5959785A/embodiment-9
- source: US5959785A
- example: Embodiment 9, Table 9 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.1
- f_number: 4.5
- half_field_deg: 18.2
- magnification: -0.189
- wavelength_um: 0.54607
- reading: AI

## Description

A lens by Asahi (Pentax) that reads documents in a color scanner, 5.3 times smaller. A thin plastic
plate beside the diaphragm has a weak diffractive pattern. It removes the color error that is left
in blue light, so that three colors focus in the same plane.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.07 nm).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ and so on, in mm, at the design
  wavelength of 546.07 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 314.532 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.2 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.026 | 3.15 | 1.83932 / 36.9 | element 1 |
| 2 | 56.007 | 2.66 | air |  |
| 3 | 19.094 | 4.18 | 1.72341 / 50 | element 2 |
| 4 | infinity | 1 | 1.65223 / 33.6 | element 3 |
| 5 | 12.347 | 7.3 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | -363.052 | 1 | 1.49379 | element 4, diffractive |
| 8 | infinity | 6.29 | air |  |
| 9 | -11.531 | 1.04 | 1.62409 / 36 | element 5 |
| 10 | -25.169 | 3.01 | 1.74435 / 44.5 | element 6 |
| 11 | -14.42 | 4.64 | air |  |
| 12 | -300.653 | 5 | 1.64368 / 44.5 | element 7 |
| 13 | -34.273 | 43.3585 | air | to the image |

Materials are the refractive index / Abbe number, where printed.


Diffractive surface:

| surface | C2 |
|---|---|
| 7 | -2.992464e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.1 | mm | 0.216 | printed | Embodiment 9, Table 9 in text.md |
| magnification | magnification |  | -0.189 |  | 0.0015 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the object is not printed. It is calculated from the printed magnification, for
  the lens alone. The patent also has a glass plate of 3.25 mm (index 1.52) under the document and a
  cover glass of 0.7 mm before the sensor, which are not in its tables or here.
- The table prints no Abbe number for the plastic plate (1.49379, acrylic).
- The patent gives the pattern as P2 = -0.548 with a path of P2 h² wavelengths, at 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 44.47309 here. The narrow beam on the axis meets at 43.3585;
  two separate calculations agree on this.
