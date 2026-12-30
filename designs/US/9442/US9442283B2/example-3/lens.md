# Endoscope objective, 5 elements, 1.0067 mm, f/3.17

- lens: US9442283B2/example-3
- source: US9442283B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0067
- f_number: 3.17
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fujifilm from the patent "Endoscopic objective lens and endoscope". It has
5 elements with spherical surfaces only. The focal length is 1.0067 mm at f/3.17, with a half field
of 56.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.76 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | 1.88299 / 40.80 |  |
| 2 | -14.4187 | 0.29 | 1.48749 / 70.23 |  |
| 3 | 0.7365 | 0.17 | air |  |
| 4 | infinity | 0.04 | air | stop |
| 5 | -3.7132 | 1.1 | 1.741 / 52.64 |  |
| 6 | -0.8886 | 0.14 | air |  |
| 7 | 12.3234 | 0.72 | 1.83481 / 42.73 |  |
| 8 | -0.9285 | 0.29 | 2.00272 / 19.32 |  |
| 9 | -2.1694 | 0.27 | air |  |
| 10 | infinity | 2.09 | 1.88299 / 40.80 | plane plate |
| 11 | infinity | 0.01 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0067 | mm | 0.00403 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 8.76 mm is printed for the numbers of Table 1. The other tables focus at
  the printed plane with the same distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
