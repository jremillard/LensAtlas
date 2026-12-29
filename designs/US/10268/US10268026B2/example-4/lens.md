# Lens with several focus positions, 9 elements, 1 to 0.984 mm, f/2.05

- lens: US10268026B2/example-4
- source: US10268026B2
- example: Example 4, TABLE-US-00004 in text.md
- type: lens with several focus positions
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 0.984
- f_number: 2.05
- half_field_deg: 38.62
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Nikon Corporation from the patent "Optical system, optical
apparatus and method for manufacturing the optical system". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 0.984 mm at f/2.05, with a half field of 38.62 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.783.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.051 | 38.624 | infinity | 0.277 | 0.675 |
| 2 | 0.996 | 2.051 | not given | 107.787 | 0.254 | 0.698 |
| 3 | 0.984 | 2.051 | not given | 27.011 | 0.19 | 0.762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1637 | 0.0865 | 1.6516 / 58.57 | element 1 |
| 2 | 0.6042 | 0.4694 | air | asphere |
| 3 | -1.7507 | 0.0703 | 1.67 / 57.35 | element 2 |
| 4 | -2.5109 | 0.0054 | air |  |
| 5 | 2.4999 | 0.1198 | 1.9108 / 35.25 | element 3 |
| 6 | -52.2956 | 0.2432 | air |  |
| 7 | infinity | 0.569 | air |  |
| 8 | infinity | 0.0054 | air | stop |
| 9 | 0.937 | 0.2274 | 1.4978 / 82.57 | element 4 |
| 10 | -2.6585 | 0.03 | air |  |
| 11 | 1.291 | 0.1576 | 1.816 / 46.59 | element 5 |
| 12 | -2.8071 | 0.0541 | 1.6398 / 34.55 | element 6 |
| 13 | 0.9366 | 0.2032 | air |  |
| 14 | -1.1194 | 0.1622 | 1.7408 / 27.74 | element 7 |
| 15 | 3.0615 | 0.1191 | 1.8513 / 40.1 | element 8 |
| 16 | -1.9609 | d16 | air | asphere |
| 17 | 3.3931 | 0.1295 | 1.618 / 63.34 | element 9 |
| 18 | -9.4947 | d18 | air |  |
| 19 | infinity | 0.0859 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.0541 | air |  |
| 21 | infinity | 0.0378 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2534 | -2.9535E-02 | -3.0881E-01 | 7.8703E-01 | -2.6992E+00 |
| 16 | 0 | 4.0859E-01 | 8.1892E-01 | -3.512E-01 | 3.6169E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.378 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.624 deg, position 1 | 0.783 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 0.996 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.378 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 0.984 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.378 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image, aspheric terms, stop, object distance.
- Positions 2 and 3 are close focus: their object distances (from surface 1) are not printed and
  were calculated so that the image falls at BF 0.0378; the printed ω there is the object height and
  the printed FNO the object-side numerical aperture. BF is printed as 0.378, which contradicts the
  total length 3.820; read as 0.0378.
- **Doubtful value** `bf_1` (calculated 0.0378252): the patent means something else, or the number
  is misprinted.
- **Doubtful values** `bf_2` (calculated 0.0286311), `bf_3` (calculated 0.00241887): printed BF
  0.378 is a misprint of 0.0378 (total length 3.820 and the paraxial image); value compared is the
  infinity back focus.
- Field: the patent prints this height for every position. The table has the angle for the distant
  object only, for the near ones the patent prints the height of the object there.
