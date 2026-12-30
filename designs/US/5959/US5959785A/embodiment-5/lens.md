# Reading lens for a scanner with a diffractive plate, 54.8 mm, f/4.5, embodiment 5

- lens: US5959785A/embodiment-5
- source: US5959785A
- example: Embodiment 5, Table 5 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.8
- f_number: 4.5
- half_field_deg: 17.7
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

- Object at a distance of 314.857 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.339 | 4.5 | 1.81077 / 40.7 | element 1 |
| 2 | 66.781 | 3.75 | air |  |
| 3 | 16.249 | 4.5 | 1.69974 / 56.2 | element 2 |
| 4 | 42.532 | 0.48 | air |  |
| 5 | 37.665 | 1.31 | 1.67158 / 32.8 | element 3 |
| 6 | 11.084 | 5.66 | air |  |
| 7 | -572.368 | 1 | 1.49379 | element 4 |
| 8 | infinity | 1.8 | air | diffractive |
| 9 | infinity | 7.26 | air | stop |
| 10 | -11.696 | 1 | 1.72311 / 29.3 | element 5 |
| 11 | -23.117 | 1.06 | air |  |
| 12 | -29.681 | 3.14 | 1.71677 / 42.9 | element 6 |
| 13 | -14.862 | 1.82 | air |  |
| 14 | -291.869 | 3.39 | 1.73234 / 54.4 | element 7 |
| 15 | -38.846 | 41.6626 | air | to the image |

Materials are the refractive index / Abbe number, where printed.


Diffractive surface:

| surface | C2 |
|---|---|
| 8 | -3.363791e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.8 | mm | 0.219 | printed | Embodiment 5, Table 5 in text.md |
| magnification | magnification |  | -0.189 |  | 0.0015 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the object is not printed. It is calculated from the printed magnification, for
  the lens alone. The patent also has a glass plate of 3.25 mm (index 1.52) under the document and a
  cover glass of 0.7 mm before the sensor, which are not in its tables or here.
- The table prints no Abbe number for the plastic plate (1.49379, acrylic).
- The patent gives the pattern as P2 = -0.616 with a path of P2 h² wavelengths, at 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 42.78012 here. The narrow beam on the axis meets at 41.6626;
  two separate calculations agree on this.
