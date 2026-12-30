# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-12
- source: US4981344A
- example: Example 12, table 12, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.1
- f_number: 10.0
- half_field_deg: 42.9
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

- Object at a distance of 256.709 from surface 1.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 42.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2668.3 | 2.5 | 1.5840 / 31.0 | asphere |
| 2 | 226.47 | 0.6 | air | asphere |
| 3 | 26.76 | 6.5 | 1.7440 / 44.9 |  |
| 4 | 46.13 | 0.8 | air |  |
| 5 | 29.83 | 2.2 | 1.6830 / 31.5 |  |
| 6 | 19.53 | 3.6 | air |  |
| 7 | 63.23 | 3.2 | 1.4914 / 57.8 |  |
| 8 | 126.81 | 4.5 | air |  |
| 9 | infinity | 4.5 | air | stop |
| 10 | -126.81 | 3.2 | 1.4914 / 57.8 |  |
| 11 | -63.23 | 3.6 | air |  |
| 12 | -19.53 | 2.2 | 1.6830 / 31.5 |  |
| 13 | -29.83 | 0.8 | air |  |
| 14 | -46.13 | 6.5 | 1.7440 / 44.9 |  |
| 15 | -26.76 | 0.6 | air |  |
| 16 | -226.47 | 2.5 | 1.5840 / 31.0 | asphere |
| 17 | 2668.3 | 256.709 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.1643E-08 | -7.0937E-12 | -9.6721E-15 | 1.0735E-16 | 0 |
| 2 | 0 | 1.6835E-18 | 7.7078E-19 | 3.8007E-19 | 4.4203E-17 | 2.0398E-19 |
| 16 | 0 | -1.6835E-18 | -7.7078E-19 | -3.8007E-19 | -4.4203E-17 | -2.0398E-19 |
| 17 | 0 | 3.1643E-08 | 7.0937E-12 | 9.6721E-15 | -1.0735E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.1 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 47.8 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
