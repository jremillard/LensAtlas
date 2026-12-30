# Endoscope objective, 5 elements, 1.0078 mm, f/3.24

- lens: US9442283B2/example-1
- source: US9442283B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0078
- f_number: 3.24
- half_field_deg: 57.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fujifilm from the patent "Endoscopic objective lens and endoscope". It has
5 elements with spherical surfaces only. The focal length is 1.0078 mm at f/3.24, with a half field
of 57.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.76 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | 1.88299 / 40.80 |  |
| 2 | -8.5932 | 0.29 | 1.43875 / 94.93 |  |
| 3 | 0.5537 | 0.19 | air |  |
| 4 | infinity | 0.04 | air | stop |
| 5 | -2.226 | 0.82 | 1.6516 / 58.55 |  |
| 6 | -0.7387 | 0.15 | air |  |
| 7 | 5.5249 | 0.73 | 1.72916 / 54.68 |  |
| 8 | -0.9407 | 0.29 | 2.00272 / 19.32 |  |
| 9 | -1.7629 | 0.3 | air |  |
| 10 | infinity | 2.12 | 1.88299 / 40.80 | plane plate |
| 11 | infinity | 0.01 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0078 | mm | 0.00403 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
