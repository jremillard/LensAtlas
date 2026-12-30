# Reading lens for a scanner with a diffractive plate, 53.3 mm, f/4.5, embodiment 2

- lens: US5959785A/embodiment-2
- source: US5959785A
- example: Embodiment 2, Table 2 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 53.3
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

- Object at a distance of 319.439 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.86 | 4.25 | 1.70557 / 41 | element 1 |
| 2 | 58.839 | 0.99 | air |  |
| 3 | 16.454 | 4.37 | 1.73234 / 54.4 | element 2 |
| 4 | 30.603 | 1 | 1.65223 / 33.6 | element 3 |
| 5 | 10.827 | 7.35 | air |  |
| 6 | -31.8 | 1.3 | 1.49379 | element 4 |
| 7 | -18.109 | 0.34 | air | diffractive |
| 8 | infinity | 1.25 | air | stop |
| 9 | -13.057 | 1.97 | 1.62409 / 36 | element 5 |
| 10 | -231.561 | 1.86 | 1.73234 / 54.4 | element 6 |
| 11 | -30.684 | 3.06 | air |  |
| 12 | -48.002 | 2.63 | 1.74795 / 44.5 | element 7 |
| 13 | -18.658 | 48.277 | air | to the image |

Materials are the refractive index / Abbe number, where printed.


Diffractive surface:

| surface | C2 |
|---|---|
| 7 | -2.424551e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.3 | mm | 0.213 | printed | Embodiment 2, Table 2 in text.md |
| magnification | magnification |  | -0.189 |  | 0.0015 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the object is not printed. It is calculated from the printed magnification, for
  the lens alone. The patent also has a glass plate of 3.25 mm (index 1.52) under the document and a
  cover glass of 0.7 mm before the sensor, which are not in its tables or here.
- The table prints no Abbe number for the plastic plate (1.49379, acrylic).
- The patent gives the pattern as P2 = -0.444 with a path of P2 h² wavelengths, at 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 49.25366 here. The narrow beam on the axis meets at 48.277;
  two separate calculations agree on this.
