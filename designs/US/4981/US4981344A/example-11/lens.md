# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-11
- source: US4981344A
- example: Example 11, table 11, in text.md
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

- Object at a distance of 256.884 from surface 1.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 42.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -714.2 | 2.5 | 1.5840 / 31.0 |  |
| 2 | 256.21 | 0.6 | air |  |
| 3 | 26.72 | 6.5 | 1.7440 / 44.9 |  |
| 4 | 45.53 | 0.8 | air |  |
| 5 | 28.4 | 2.2 | 1.6830 / 31.5 |  |
| 6 | 19.15 | 3.6 | air |  |
| 7 | 67.33 | 3.2 | 1.4914 / 57.8 |  |
| 8 | 144.47 | 4.5 | air |  |
| 9 | infinity | 4.5 | air | stop |
| 10 | -144.47 | 3.2 | 1.4914 / 57.8 |  |
| 11 | -67.33 | 3.6 | air |  |
| 12 | -19.15 | 2.2 | 1.6830 / 31.5 |  |
| 13 | -28.4 | 0.8 | air |  |
| 14 | -45.53 | 6.5 | 1.7440 / 44.9 |  |
| 15 | -26.72 | 0.6 | air |  |
| 16 | -256.21 | 2.5 | 1.5840 / 31.0 |  |
| 17 | 714.2 | 256.884 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 47.8 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
