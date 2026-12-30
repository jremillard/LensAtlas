# Camera lens, 11 elements, 1 mm, f/1.3

- lens: US4025169A/example-19
- source: US4025169A
- example: Example 19 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 26.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.3, with a half
field of 26.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.38273 | 0.139963 | 1.63854 / 55.38 | element 1 |
| 2 | 1.61177 | 0.370064 | air |  |
| 3 | -52.57847 | 0.244159 | 1.6727 / 32.2 | element 2 |
| 4 | -4.06399 | 0.301373 | air |  |
| 5 | 1.98189 | 0.406607 | 1.744 / 44.77 | element 3 |
| 6 | 0.83213 | 0.954689 | air |  |
| 7 | -1.00073 | 0.643115 | 1.62299 / 58.06 | element 4 |
| 8 | -1.38657 | 0.088154 | air |  |
| 9 | 4.65051 | 0.300803 | 1.62299 / 58.06 | element 5 |
| 10 | -3.79456 | 0.001678 | air |  |
| 11 | 1.71929 | 0.334326 | 1.70181 / 41.02 | element 6 |
| 12 | 7.69345 | 0.341608 | air |  |
| 13 | 5.24069 | 0.093388 | 1.80518 / 25.43 | element 7 |
| 14 | 1.26146 | 0.211105 | air |  |
| 15 | 7.85137 | 0.108288 | 1.80518 / 25.43 | element 8 |
| 16 | 1.57841 | 0.319259 | 1.48749 / 70.45 | element 9 |
| 17 | -2.70741 | 0.001678 | air |  |
| 18 | 1.87531 | 0.181039 | 1.65844 / 50.88 | element 10 |
| 19 | -300.6715 | 0.001678 | air |  |
| 20 | 4.84509 | 0.326071 | 1.62299 / 58.06 | element 11 |
| 21 | -23.38907 | 1.37352 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 19 in text.md |
| bf | paraxial focus from the last surface |  | 1.37352 | mm | 0.001 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.770.
- Radius R'8 is printed as +300.6715. Used: -300.6715. With it the focal length and the image
  distance are exactly as printed (1.00000 and 1.3735), as printed they are 1.0069 and 1.3844.
- The table was read by an AI from the text of the patent and traced before it was taken.
