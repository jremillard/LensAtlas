# Endoscope objective, 6 elements, 0.749 mm, f/2.5

- lens: US10564406B2/example-7
- source: US10564406B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.749
- f_number: 2.5
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with 1 aspheric surface. The focal length is 0.749 mm at f/2.5, with a half field of 39.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 40.9 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4324 | 0.3126 | 1.8061 / 40.92 | asphere |
| 2 | 0.6524 | 0.5442 | air |  |
| 3 | 1.8152 | 0.5699 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.0734 | air |  |
| 5 | infinity | 0.3604 | 1.52134 / 65.13 | plane plate |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.045 | air | stop |
| 8 | -1.3459 | 0.5837 | 1.84666 / 23.78 |  |
| 9 | -1.2341 | 0.034 | air |  |
| 10 | 2.9042 | 0.7599 | 1.72916 / 54.68 |  |
| 11 | -0.8862 | 0.3028 | 1.92286 / 18.90 |  |
| 12 | -2.4801 | 0.0924 | air |  |
| 13 | 2.1358 | 0.5495 | 1.755 / 52.32 |  |
| 14 | 4.6796 | 0.3801 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 | plane plate |
| 16 | infinity | 0.5 | 1.5051 / 63.26 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.3469E-02 | -4.441E-02 | 3.9131E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.749 | mm | 0.003 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
