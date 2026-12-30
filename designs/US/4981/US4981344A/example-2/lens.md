# Symmetric wide-angle copying lens, 140 mm F/9

- lens: US4981344A/example-2
- source: US4981344A
- example: Example 2, table 2, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.1
- f_number: 9.0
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

- Object at a distance of 255.41 from surface 1.
- Stop: surface 9.
- F-number 9 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -328.14 | 2.337 | 1.59551 / 39.23 | asphere |
| 2 | 268.643 | 1.402 | air | asphere |
| 3 | 30.67 | 7.166 | 1.76500 / 46.25 |  |
| 4 | 57.481 | 1.96 | air |  |
| 5 | 39.596 | 2.325 | 1.68300 / 31.52 |  |
| 6 | 23.039 | 2.914 | air |  |
| 7 | 60.356 | 3.476 | 1.71700 / 47.86 |  |
| 8 | 129.525 | 4.91 | air |  |
| 9 | infinity | 4.91 | air | stop |
| 10 | -129.525 | 3.476 | 1.71700 / 47.86 |  |
| 11 | -60.356 | 2.914 | air |  |
| 12 | -23.039 | 2.325 | 1.68300 / 31.52 |  |
| 13 | -39.596 | 1.96 | air |  |
| 14 | -57.481 | 7.166 | 1.76500 / 46.25 |  |
| 15 | -30.67 | 1.402 | air |  |
| 16 | -268.643 | 2.337 | 1.59551 / 39.23 | asphere |
| 17 | 328.14 | 255.41 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.7343E-08 | -5.6912E-12 | -8.7898E-15 | 1.07E-16 | 0 |
| 2 | 0 | 1.5866E-18 | 4.7804E-19 | 6.5249E-20 | 4.625E-17 | 2.0345E-19 |
| 16 | 0 | -1.5866E-18 | -4.7804E-19 | -6.5249E-20 | -4.625E-17 | -2.0345E-19 |
| 17 | 0 | 3.7343E-08 | 5.6912E-12 | 8.7898E-15 | -1.07E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.1 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 52.979 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gap behind the stop is missing in the table. The lens is symmetric, and the printed total
  length needs it: 4.910 mm.
- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
