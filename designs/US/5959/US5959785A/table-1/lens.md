# Reading lens for a scanner with a diffractive plate, 54.4 mm, f/4.5, embodiment 1

- lens: US5959785A/table-1
- source: US5959785A
- example: Embodiment 1, Table 1 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.4
- f_number: 4.5
- half_field_deg: 18.1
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

- Object at a distance of 315.648 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.268 | 4.38 | 1.70557 / 41 | element 1 |
| 2 | 55.103 | 3.52 | air |  |
| 3 | 16.37 | 3.33 | 1.77621 / 49.3 | element 2 |
| 4 | 61.435 | 1 | 1.67158 / 32.8 | element 3 |
| 5 | 11.559 | 6.53 | air |  |
| 6 | infinity | 1 | 1.49379 | element 4 |
| 7 | 620.175 | 0 | air | diffractive |
| 8 | infinity | 7.77 | air | stop |
| 9 | -12.43 | 1 | 1.62409 / 36 | element 5 |
| 10 | -66.672 | 3.43 | 1.77621 / 49.3 | element 6 |
| 11 | -16.408 | 4.44 | air |  |
| 12 | -183.577 | 7.38 | 1.74795 / 44.5 | element 7 |
| 13 | -41.054 | 37.8777 | air | to the image |

Materials are the refractive index / Abbe number, where printed.


Diffractive surface:

| surface | C2 |
|---|---|
| 7 | -3.101678e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.4 | mm | 0.218 | printed | Embodiment 1, Table 1 in text.md |
| magnification | magnification |  | -0.189 |  | 0.0015 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the object is not printed. It is calculated from the printed magnification, for
  the lens alone. The patent also has a glass plate of 3.25 mm (index 1.52) under the document and a
  cover glass of 0.7 mm before the sensor, which are not in its tables or here.
- The table prints no Abbe number for the plastic plate (1.49379, acrylic).
- The patent gives the pattern as P2 = -0.568 with a path of P2 h² wavelengths, at 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 38.95489 here. The narrow beam on the axis meets at 37.8777;
  two separate calculations agree on this.
