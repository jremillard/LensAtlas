# Wide-angle lens for an underwater camera, 9 elements, 12.49 mm, f/2.85

- lens: US5579169A/table-2
- source: US5579169A
- example: Table 2 in text.md
- type: camera lens, underwater
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.49
- f_number: 2.85
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens, underwater by Nikon Corporation from the patent "Underwater wide angle lens". It has
9 elements with spherical surfaces only. The focal length is 12.49 mm at f/2.85, with a half field
of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.33306 / 54 | water |
| 2 | 70 | 8 | 1.49108 / 57.5 | element 1 |
| 3 | 47.999 | 20 | air |  |
| 4 | 108 | 3 | 1.67025 / 57.5 | element 2 |
| 5 | 17.855 | 12 | air |  |
| 6 | 74.492 | 2.3 | 1.6968 / 55.6 | element 3 |
| 7 | 16.828 | 2.4 | air |  |
| 8 | 29.323 | 10.9 | 1.59507 / 35.5 | element 4 |
| 9 | -15.666 | 13.5 | 1.79668 / 45.4 | element 5 |
| 10 | -36.2 | 10.3 | air |  |
| 11 | 77.574 | 1.5 | 1.79631 / 40.9 | element 6 |
| 12 | 20.537 | 4.7 | 1.5186 / 69.9 | element 7 |
| 13 | -50.576 | 1 | air |  |
| 14 | 76.226 | 5.2 | 1.5186 / 69.9 | element 8 |
| 15 | -16.237 | 1.5 | 1.80518 / 25.3 | element 9 |
| 16 | -23.312 | 1.5 | air |  |
| 17 | infinity | 1.2 | 1.5168 / 64.1 | plate |
| 18 | infinity | 39.00973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.49 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the fourth and the fifth lens group, surfaces 10 and 11, and does
  not print its distance.
- Surface 1 is not a part of the lens: it is a plane with water behind it, because the object lies
  in water. The surfaces of the patent begin at 2 here.
- The printed focal length is the one on the picture side with water in front. The printed field
  angle is measured in the water.
- The index of surface 14 is printed as 1.51680 with the Abbe number 69.9. Used here: 1.51860, the
  index printed for the other glass with 69.9; 1.51680 belongs to 64.1. The focal length then fits
  better.
- The radius of surface 3 (R_2 in the patent) is printed as 39.999, the number of the first example.
  Used here: 47.999, calculated from the printed shape factor q = -5.36. With it the focal length is
  right; with 39.999 it is 5 % too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
