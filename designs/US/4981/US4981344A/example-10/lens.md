# Symmetric wide-angle copying lens, 140 mm F/10

- lens: US4981344A/example-10
- source: US4981344A
- example: Example 10, table 10, in text.md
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

- Object at a distance of 261.602 from surface 1.
- Stop: surface 8.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 42.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 477.167 | 3.2 | 1.59551 / 39.23 |  |
| 2 | 117.959 | 1.9 | air |  |
| 3 | 33.095 | 6.4 | 1.78560 / 42.81 |  |
| 4 | 45.366 | 3.6 | 1.64796 / 31.23 |  |
| 5 | 27.473 | 1.3 | air |  |
| 6 | 50.058 | 2.1 | 1.75450 / 51.57 |  |
| 7 | 119.78 | 4 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | -119.78 | 2.1 | 1.75450 / 51.57 |  |
| 10 | -50.058 | 1.3 | air |  |
| 11 | -27.473 | 3.6 | 1.64769 / 31.23 |  |
| 12 | -45.366 | 6.4 | 1.78560 / 42.81 |  |
| 13 | -33.095 | 1.9 | air |  |
| 14 | -117.959 | 3.2 | 1.59551 / 39.23 |  |
| 15 | -477.167 | 261.606 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140 | mm | 0.3 | printed | head of the table |
| length | sum of all thicknesses, surface 1 to the last one |  | 45 | mm | 0.01 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third lens is printed as 1.64796 and that of its mirror twin, the sixth, as
  1.64769. One of them is a misprint. Both are kept; the difference does not matter.
- Magnification: not printed. The lens is symmetric and copies a page at its own size, so -1 is
  taken, and the distances of page and copy are calculated with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
