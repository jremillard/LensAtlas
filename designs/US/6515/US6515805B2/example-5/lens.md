# Zoom lens, 4 elements, 2.1 to 4.1 mm, f/3.26 to 4.1

- lens: US6515805B2/example-5
- source: US6515805B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.1 to 4.1
- f_number: 3.26 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 4 elements and 4
aspheric surfaces. The focal length is 2.1 to 4.1 mm at f/3.26 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 2.1 | 3.26 | 5.712 | 0.757 | 0.8841454 |
| 2 | 3.1 | 3.69 | 2.892 | 1.217 | 0.9058678 |
| 3 | 4.1 | 4.1 | 1.418 | 1.675 | 0.9288832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.554 | 0.8 | 1.522 / 52.2 | element 1, asphere |
| 2 | 2.283 | d2 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | 2.248 | 1.923 | 1.84839 / 40.17 | element 2, asphere |
| 5 | -1.508 | 1 | 1.84666 / 23.82 | element 3 |
| 6 | 6.295 | d6 | air | asphere |
| 7 | infinity | 1 | 1.5168 / 64.2 | element 4 |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.7609E-03 | -3.1656E-04 | -1.1109E-04 | 8.596E-06 |
| 2 | 0 | 1.0958E-02 | 6.9338E-04 | -1.1295E-03 | 0 |
| 4 | 0 | 1.3736E-04 | -7.9399E-03 | 1.1403E-02 | 3.198E-04 |
| 6 | 0 | 5.4167E-02 | 1.5475E-02 | -2.0373E-03 | 1.9488E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.1 | mm | 0.0084 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.0124 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 4.1 | mm | 0.0164 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 2.1373), `f_3`
  (calculated 4.083). The printed focal lengths are rounded to two digits.
- A6 of surface 6 is printed as 0.15475 and was read as 0.015475: only then do rays over the full
  aperture and field meet.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
