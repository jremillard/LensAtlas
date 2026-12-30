# Rod-shaped stereo attachment for a surgical microscope, 60 degrees, 8x

- lens: US5612816A/table-iv
- source: US5612816A
- example: Table IV, in text.md
- type: microscope relay lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A thin rod that is put on a surgical microscope to look into narrow deep openings of the body in
three dimensions. Both eyes look through different parts of the same lenses. A main objective, long
glass rods with cemented triplets that hand the picture on, a prism, and a wide-angle front part.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line, from the glass catalogs for the glasses named
  in the table.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 26.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.387 | 3 | 1.60562 / 43.93 | BaF4 |
| 2 | -14.855 | 1 | 1.7847 / 26.08 | SF56A |
| 3 | -35.227 | 0 | air |  |
| 4 | infinity | 48.62 | 1.65113 / 55.89 | LAKN22 |
| 5 | infinity | 0 | air |  |
| 6 | 20.833 | 4 | 1.60342 / 38.03 | F5 |
| 7 | -7.9433 | 2 | 1.7847 / 26.08 | SF56A |
| 8 | -15.51 | 0 | air |  |
| 9 | infinity | 53.85 | 1.65113 / 55.89 | LAKN22 |
| 10 | infinity | 0 | air |  |
| 11 | 15.51 | 2 | 1.7847 / 26.08 | SF56A |
| 12 | 7.9433 | 4 | 1.60342 / 38.03 | F5 |
| 13 | -7.9433 | 2 | 1.7847 / 26.08 | SF56A |
| 14 | -15.51 | 0 | air |  |
| 15 | infinity | 53.85 | 1.65113 / 55.89 | LAKN22 |
| 16 | infinity | 0 | air |  |
| 17 | 15.51 | 2 | 1.7847 / 26.08 | SF56A |
| 18 | 7.9433 | 4 | 1.60342 / 38.03 | F5 |
| 19 | -7.9433 | 2 | 1.7847 / 26.08 | SF56A |
| 20 | -15.51 | 0 | air |  |
| 21 | infinity | 53.85 | 1.65113 / 55.89 | LAKN22 |
| 22 | infinity | 0 | air |  |
| 23 | 19.5208 | 3 | 1.61772 / 49.77 | SSKN8 |
| 24 | -9.60378 | 1 | 1.7847 / 26.08 | SF56A |
| 25 | -40.4719 | 0 | air |  |
| 26 | 11.1552 | 2 | 1.60342 / 38.03 | F5 |
| 27 | -250 | 0 | air |  |
| 28 | infinity | 17.11 | 1.72825 / 28.41 | SF10 |
| 29 | infinity | 0.5 | air |  |
| 30 | -6.1514 | 2 | 1.72825 / 28.41 | SF10 |
| 31 | -3.25855 | 1 | 1.56384 / 60.8 | SK11 |
| 32 | 69.5948 | 1 | air |  |
| 33 | -3.37032 | 1 | 1.60562 / 43.93 | BaF4 |
| 34 | -11.0651 | 1 | air |  |
| 35 | -3.79897 | 1.5 | 1.5168 / 64.17 | BK7 |
| 36 | -8.59761 | 46 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 46 | mm | 13.5 | printed | work distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the microscope to the patient, so light enters parallel from the microscope
  side and the image plane is the observed object.
- The table prints in each row the thickness and glass in front of the surface.
- For exactly parallel light the image is 58.8 behind the last surface, printed is a work distance
  of 46.0. That is a difference of 0.1 dioptre on the microscope side, which the focus of the
  microscope takes up. The glasses are known only by name and the path is 300 mm long.
- The image height is half of the printed field of 52 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
