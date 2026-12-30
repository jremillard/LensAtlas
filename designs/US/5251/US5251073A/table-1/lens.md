# Wide-angle lens, 4 elements, 2.997 mm, f/2

- lens: US5251073A/table-1
- source: US5251073A
- example: TABLE I in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.997
- f_number: 2
- half_field_deg: 61
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Schneider for CCD cameras in image processing. It sees 122 degrees at f/2, with
aspheric surfaces that hold the edges bright and sharp. It has 4 elements. The focal length is 2.997
mm.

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
- Half field: 61 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1470.82 | 1.21 | 1.7292 / 54.7 | element 1, asphere |
| 2 | 5.902 | 9 | air |  |
| 3 | infinity | 6.56 | air | stop |
| 4 | 10.15 | 7 | 1.6405 / 60.1 | element 2 |
| 5 | -6.32 | 0.86 | 1.8467 / 23.83 | element 3 |
| 6 | -111.958 | 0.1 | air |  |
| 7 | 14.87 | 5.79 | 1.7725 / 49.6 | element 4, asphere |
| 8 | -8.64 | 6.712815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.40428E-04 | -4.32607E-06 | 5.76946E-08 | -3.56679E-10 |
| 7 | 0 | -8.5253E-04 | -9.47159E-06 | 1.51413E-07 | -1.39941E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.997 | mm | 0.012 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is stopped at surface 3, the diaphragm "approximately in the center" of the large air
  space.
- The printed focal length is 0.3 percent shorter than the calculated one; it may belong to another
  wavelength.
- The patent prints the term F of surface 1 as 0.576946 x 10^-6. At the edge of that surface it
  alone would be 25 mm deep, and light from more than 40 degrees could not pass. With 10^-7 (5.76946
  x 10^-8 for r^8) the pictures of points at 45, 55 and 61 degrees are sharpest, with 10^-8 they are
  about four times as wide. Read as 0.576946 x 10^-7.
- The table was read by an AI from the text of the patent and traced before it was taken.
