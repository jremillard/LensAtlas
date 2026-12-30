# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-4
- source: US4981344A
- example: Example 4, table 4, in text.md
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

- Object at a distance of 254.96 from surface 1.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -353.633 | 2.26 | 1.58400 / 31.00 | asphere |
| 2 | 267.34 | 1.307 | air | asphere |
| 3 | 30.695 | 7.3 | 1.76200 / 40.36 |  |
| 4 | 57.413 | 1.963 | air |  |
| 5 | 39.566 | 2.404 | 1.68300 / 31.52 |  |
| 6 | 23.036 | 2.767 | air |  |
| 7 | 60.747 | 3.426 | 1.72000 / 54.71 |  |
| 8 | 126.835 | 5.241 | air |  |
| 9 | infinity | 5.241 | air | stop |
| 10 | -126.835 | 3.426 | 1.72000 / 54.71 |  |
| 11 | -60.747 | 2.767 | air |  |
| 12 | -23.036 | 2.404 | 1.68300 / 31.52 |  |
| 13 | -39.566 | 1.963 | air |  |
| 14 | -57.413 | 7.3 | 1.76200 / 40.36 |  |
| 15 | -30.695 | 1.307 | air |  |
| 16 | -267.34 | 2.26 | 1.58400 / 31.00 | asphere |
| 17 | 353.633 | 254.96 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.1552E-08 | -7.3194E-12 | -7.4588E-15 | 9.3016E-17 | 0 |
| 2 | 0 | 7.308E-19 | 3.4386E-19 | 4.886E-20 | 4.2997E-17 | 1.6241E-19 |
| 16 | 0 | -7.308E-19 | -3.4386E-19 | -4.886E-20 | -4.2997E-17 | -1.6241E-19 |
| 17 | 0 | 3.1552E-08 | 7.3194E-12 | 7.4588E-15 | -9.3016E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.1 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 53.337 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
