# Endoscope objective, 6 elements, 0.726 mm, f/2.2

- lens: US10564406B2/example-1
- source: US10564406B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.726
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with 1 aspheric surface. The focal length is 0.726 mm at f/2.2, with a half field of 38
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 53.4 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2851 | 0.25 | 1.8061 / 40.92 | asphere |
| 2 | 0.639 | 0.595 | air |  |
| 3 | 1.961 | 0.6 | 2.0033 / 28.27 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.3 | 1.52134 / 74.98 | plane plate |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.045 | air | stop |
| 8 | -1.02 | 0.6 | 2.0033 / 28.27 |  |
| 9 | -1.132 | 0.16 | air |  |
| 10 | 4.021 | 0.65 | 1.72916 / 54.68 |  |
| 11 | -0.856 | 0.3 | 1.92286 / 18.90 |  |
| 12 | -2.297 | 0.06 | air |  |
| 13 | 1.354 | 0.48 | 1.51633 / 64.14 |  |
| 14 | 6.202 | 0.408 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 | plane plate |
| 16 | infinity | 0.35 | 1.51633 / 64.14 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.2173E-01 | -5.6561E-02 | 6.7563E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.726 | mm | 0.0029 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
