# Reading lens for a scanner with a diffractive plate, 55 mm, f/4.5, embodiment 6

- lens: US5959785A/embodiment-6
- source: US5959785A
- example: Embodiment 6, Table 6 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 55
- f_number: 4.5
- half_field_deg: 17.9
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

- Object at a distance of 317.022 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.86 | 4.5 | 1.80811 / 46.3 | element 1 |
| 2 | 64.191 | 2.91 | air |  |
| 3 | 18.525 | 4.5 | 1.69974 / 56.2 | element 2 |
| 4 | 36.457 | 1.31 | 1.67158 / 32.8 | element 3 |
| 5 | 12.25 | 6.75 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | infinity | 1.2 | 1.49379 | element 4, diffractive |
| 8 | 318.023 | 8.44 | air |  |
| 9 | -12.875 | 0.9 | 1.72311 / 29.3 | element 5 |
| 10 | -28.301 | 1.8 | air |  |
| 11 | -30.308 | 3.35 | 1.71677 / 42.9 | element 6 |
| 12 | -16.723 | 0.1 | air |  |
| 13 | infinity | 3.51 | 1.73234 / 54.4 | element 7 |
| 14 | -36.768 | 41.5264 | air | to the image |

Materials are the refractive index / Abbe number, where printed.


Diffractive surface:

| surface | C2 |
|---|---|
| 7 | -3.473005e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | Embodiment 6, Table 6 in text.md |
| magnification | magnification |  | -0.189 |  | 0.0015 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the object is not printed. It is calculated from the printed magnification, for
  the lens alone. The patent also has a glass plate of 3.25 mm (index 1.52) under the document and a
  cover glass of 0.7 mm before the sensor, which are not in its tables or here.
- The table prints no Abbe number for the plastic plate (1.49379, acrylic).
- The patent gives the pattern as P2 = -0.636 with a path of P2 h² wavelengths, at 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 42.66931 here. The narrow beam on the axis meets at 41.5264;
  two separate calculations agree on this.
