# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-5
- source: US4981344A
- example: Example 5, table 5, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.1
- f_number: 10.0
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for copying machines that light up and copy the whole page at once instead of
scanning it, by Minolta. Eight elements, the same in front of and behind the stop. The strong bent
lenses near the stop allow the wide field. The outermost surfaces are aspheres. From the patent
"Wide angle lens system for use in copying machine".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 256.246 from surface 1.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -375.697 | 2.5 | 1.58400 / 31.00 | asphere |
| 2 | 295.734 | 0.6 | air | asphere |
| 3 | 30.758 | 7.338 | 1.76200 / 40.36 |  |
| 4 | 55.308 | 1.3 | air |  |
| 5 | 39.296 | 2.456 | 1.68300 / 31.52 |  |
| 6 | 23.329 | 2.765 | air |  |
| 7 | 66.366 | 3.426 | 1.72000 / 54.71 |  |
| 8 | 146.95 | 5.268 | air |  |
| 9 | infinity | 5.268 | air | stop |
| 10 | -146.95 | 3.426 | 1.72000 / 54.71 |  |
| 11 | -66.366 | 2.765 | air |  |
| 12 | -23.329 | 2.456 | 1.68300 / 31.52 |  |
| 13 | -39.296 | 1.3 | air |  |
| 14 | -55.308 | 7.338 | 1.76200 / 40.36 |  |
| 15 | -30.758 | 0.6 | air |  |
| 16 | -295.734 | 2.5 | 1.58400 / 31.00 | asphere |
| 17 | 375.697 | 256.246 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.1643E-08 | -7.0937E-12 | -9.6721E-15 | 1.0735E-16 | 0 |
| 2 | 0 | 6.5283E-19 | 2.943E-19 | 4.1994E-20 | 4.422E-17 | 2.0208E-19 |
| 16 | 0 | -6.5283E-19 | -2.943E-19 | -4.1994E-20 | -4.422E-17 | -2.0208E-19 |
| 17 | 0 | 3.1643E-08 | 7.0937E-12 | 9.6721E-15 | -1.0735E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.1 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 51.306 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
