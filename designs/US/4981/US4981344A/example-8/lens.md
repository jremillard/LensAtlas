# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-8
- source: US4981344A
- example: Example 8, table 8, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.0
- f_number: 10.0
- half_field_deg: 42.9
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for copying machines that light up and copy the whole page at once instead of
scanning it, by Minolta. Eight elements, the same in front of and behind the stop. The strong bent
lenses near the stop allow the wide field. From the patent "Wide angle lens system for use in
copying machine".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 256.523 from surface 1.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 42.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -703.838 | 2.5 | 1.59551 / 39.23 |  |
| 2 | 262.18 | 0.2 | air |  |
| 3 | 30.813 | 7 | 1.76500 / 46.25 |  |
| 4 | 57.694 | 2 | air |  |
| 5 | 39.169 | 2 | 1.68300 / 31.52 |  |
| 6 | 23.27 | 3 | air |  |
| 7 | 61.902 | 3.1 | 1.72000 / 52.14 |  |
| 8 | 109.469 | 5 | air |  |
| 9 | infinity | 5 | air | stop |
| 10 | -109.469 | 3.1 | 1.72000 / 52.14 |  |
| 11 | -61.902 | 3 | air |  |
| 12 | -23.27 | 2 | 1.68300 / 31.52 |  |
| 13 | -39.169 | 2 | air |  |
| 14 | -57.694 | 7 | 1.76500 / 46.25 |  |
| 15 | -30.813 | 0.2 | air |  |
| 16 | -262.18 | 2.5 | 1.59551 / 39.23 |  |
| 17 | 703.838 | 256.523 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 49.6 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
