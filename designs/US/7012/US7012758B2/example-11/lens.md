# Wide-angle projection lens for a mirror chip, 10.3 mm, F/2.5

- lens: US7012758B2/example-11
- source: US7012758B2
- example: Example 11 (Table 31), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.3
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a flat rear projection television with a chip of tiny mirrors (DMD), by Konica
Minolta. A long empty space for a mirror inside the lens bends the light, so that the box of the set
can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 683 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.749 | 5.3 | 1.5891 / 61.25 |  |
| 2 | 47.1267 | 8.5424 | air |  |
| 3 | 57.1177 | 4 | 1.5251 / 56.38 |  |
| 4 | 29.8856 | 25.3512 | air | asphere |
| 5 | -347.055 | 3 | 1.5891 / 61.25 |  |
| 6 | 39.1129 | 95.7448 | air |  |
| 7 | 143.399 | 3.8457 | 1.7433 / 49.22 |  |
| 8 | -262.115 | 0.2 | air |  |
| 9 | 120.99 | 3.3505 | 1.6200 / 36.30 |  |
| 10 | 6334.13 | 39.824 | air |  |
| 11 | infinity | 15.0437 | air | stop |
| 12 | -30.4404 | 1 | 1.8061 / 33.27 |  |
| 13 | 271.044 | 3.0862 | 1.4875 / 70.44 |  |
| 14 | -32.101 | 11.3702 | air |  |
| 15 | 476.919 | 1.5 | 1.8061 / 33.27 |  |
| 16 | 49.3454 | 6.552 | 1.4875 / 70.44 |  |
| 17 | -51.1172 | 0.2 | air |  |
| 18 | 106.68 | 4.0831 | 1.4875 / 70.44 |  |
| 19 | -91.0747 | 0.2 | air |  |
| 20 | 49.5118 | 5.7027 | 1.4875 / 70.44 |  |
| 21 | -120.639 | 7.1 | air |  |
| 22 | infinity | 38 | 1.6074 / 56.71 | prism |
| 23 | infinity | 3 | air |  |
| 24 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.137677 | 8.83366E-07 | -5.01245E-10 | -7.21272E-13 | 1.09215E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.04 | printed | text above Table 31 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- Surface 11 (stop): the patent prints the thickness 21.0437. With that the focal length is 10.73 mm
  instead of the printed 10.30, and the focus lies 0.43 mm in front of the picture chip. With
  15.0437 the focal length is 10.26 mm, the light meets at 0.52 mm as in all other examples (0.5
  printed), and the light leaves the lens parallel to the axis at the side of the chip as the text
  demands. The first two digits are a misprint, corrected here.
- The calculated focal length is 0.4 % shorter than the printed one, by almost the same amount in
  Examples 1 to 9. The patent traces at the e line but prints the index at the d line; that explains
  only a part of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
