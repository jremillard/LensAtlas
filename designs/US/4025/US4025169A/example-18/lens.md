# Camera lens, 12 elements, 1 mm, f/1.03

- lens: US4025169A/example-18
- source: US4025169A
- example: Example 18 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.03
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements with spherical surfaces only. The focal length is 1 mm at f/1.03, with a half
field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.17554 | 0.147782 | 1.744 | element 1 |
| 2 | 1.72019 | 0.373225 | air |  |
| 3 | 5.39546 | 0.683184 | 1.744 | element 2 |
| 4 | -1.82276 | 0.1325 | 1.72293 | element 3 |
| 5 | -6.47118 | 0.186613 | air |  |
| 6 | 2.19333 | 0.114355 | 1.78831 | element 4 |
| 7 | 0.96524 | 0.615604 | air |  |
| 8 | -1.51067 | 1.206328 | 1.5677 | element 5 |
| 9 | -2.27995 | 0.589354 | air |  |
| 10 | 76.89089 | 0.378144 | 1.58215 | element 6 |
| 11 | -4.93095 | 0.054395 | air |  |
| 12 | 1.94227 | 0.672095 | 1.76302 | element 7 |
| 13 | -13.11638 | 0.276209 | air |  |
| 14 | -6.06972 | 0.092661 | 1.84666 | element 8 |
| 15 | 1.73584 | 0.300766 | air |  |
| 16 | -17.50515 | 0.09004 | 1.81003 | element 9 |
| 17 | 1.63509 | 0.575886 | 1.68714 | element 10 |
| 18 | -3.44805 | 0.002056 | air |  |
| 19 | 3.83796 | 0.27129 | 1.69782 | element 11 |
| 20 | -7.65103 | 0.00254 | air |  |
| 21 | 2.20451 | 0.291411 | 1.6289 | element 12 |
| 22 | infinity | 1.5725 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 18 in text.md |
| bf | paraxial focus from the last surface |  | 1.5725 | mm | 0.001 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.970.
- The indices of lenses L3b and L5a and the thickness of lens L5b are damaged in the description;
  they are taken from the claim. The distance s34 is 0.615604 in the description and 0.61504 in the
  claim; the first gives the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
