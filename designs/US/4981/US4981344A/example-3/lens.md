# Symmetric wide-angle copying lens, 140 mm F/8

- lens: US4981344A/example-3
- source: US4981344A
- example: Example 3, table 3, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.1
- f_number: 8.0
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

- Object at a distance of 255.827 from surface 1.
- Stop: surface 9.
- F-number 8 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -289.649 | 2.328 | 1.59551 / 39.23 | asphere |
| 2 | 269.528 | 1.394 | air | asphere |
| 3 | 30.647 | 7.084 | 1.76500 / 46.25 |  |
| 4 | 57.742 | 1.996 | air |  |
| 5 | 39.502 | 2.131 | 1.68300 / 31.52 |  |
| 6 | 23.066 | 3.101 | air |  |
| 7 | 59.905 | 4.336 | 1.71700 / 47.86 |  |
| 8 | 131.097 | 4.207 | air |  |
| 9 | infinity | 4.207 | air | stop |
| 10 | -131.097 | 4.336 | 1.71700 / 47.86 |  |
| 11 | -59.905 | 3.101 | air |  |
| 12 | -23.066 | 2.131 | 1.68300 / 31.52 |  |
| 13 | -39.502 | 1.996 | air |  |
| 14 | -57.742 | 7.084 | 1.76500 / 46.25 |  |
| 15 | -30.647 | 1.394 | air |  |
| 16 | -269.528 | 2.328 | 1.59551 / 39.23 | asphere |
| 17 | 289.649 | 255.827 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.3312E-08 | 4.0841E-12 | 7.925E-16 | 1.1093E-16 | 0 |
| 2 | 0 | 1.2169E-18 | 4.9885E-19 | 7.0215E-20 | 5.5175E-17 | 2.5278E-19 |
| 16 | 0 | -1.2169E-18 | -4.9885E-19 | -7.0215E-20 | -5.5175E-17 | -2.5278E-19 |
| 17 | 0 | 4.3312E-08 | -4.0841E-12 | -7.925E-16 | -1.1093E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.1 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 53.153 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
