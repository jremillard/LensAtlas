# Zoom lens for compact cameras, 4 elements, 39 to 126.1 mm, f/3.65 to 11.81

- lens: US6236515B1/embodiment-9
- source: US6236515B1
- example: Embodiment 9, in text.md
- type: zoom lens for compact cameras
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 126.1
- f_number: 3.65 to 11.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39 to 126.1 mm at f/3.65 to 11.81. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 + C14 r^14 in mm at the design wavelength of 587.6 nm, first order. At another wavelength
  λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 39 | 3.65 | 15.99 | 8.86596 |
| 2 | 75 | 7.03 | 6.407 | 41.03375 |
| 3 | 126.1 | 11.81 | 2.2 | 86.69047 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.688 | 2.5 | 1.84506 / 23.66 | element 1, diffractive, asphere |
| 2 | 17.79 | 3.2 | air | asphere |
| 3 | -443.624 | 3.005 | 1.58267 / 46.43 | element 2 |
| 4 | -11.385 | 1.7 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -90.552 | 3.2 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -29.753 | 4.205 | air | asphere |
| 8 | -11.685 | 1 | 1.7859 / 43.93 | element 4 |
| 9 | -59.522 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.21594E-04 | -2.28864E-06 | 6.92809E-09 | -2.1445E-10 | 0 | 0 |
| 2 | 0 | -2.76892E-04 | -1.5737E-06 | 3.12134E-08 | 2.37775E-11 | -3.80414E-12 | 0 |
| 6 | 0 | 5.84118E-05 | 1.03875E-06 | -6.21676E-08 | 1.40589E-09 | -1.4008E-11 | 5.49874E-14 |
| 7 | 0 | -5.11476E-06 | 1.38172E-06 | -8.20593E-08 | 1.73412E-09 | -1.7153E-11 | 6.65304E-14 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.000335464 | 3.84283E-06 | 4.24168E-07 | -2.40853E-08 | 6.32445E-11 | 1.85578E-11 | -3.09215E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 9, in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Embodiment 9, in text.md |
| f_3 | focal length | position 3 | 126.1 | mm | 0.504 | printed | Embodiment 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A8 of surface 6 is printed "-6.21676E-0", the last digit of the exponent
  is lost. E-08 is the only power of ten that keeps the picture sharp. A10 of surface 1 is printed
  "-0.214450E-090", read as E-09.
- The table was read by an AI from the text of the patent and traced before it was taken.
