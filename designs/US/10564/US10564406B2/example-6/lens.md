# Endoscope objective, 6 elements, 0.832 mm, f/2.5

- lens: US10564406B2/example-6
- source: US10564406B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.832
- f_number: 2.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with 1 aspheric surface. The focal length is 0.832 mm at f/2.5, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 43.6 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9113 | 0.2875 | 1.8061 / 40.92 | asphere |
| 2 | 0.7315 | 0.7068 | air |  |
| 3 | 2.1993 | 0.5667 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.0546 | air |  |
| 5 | infinity | 0.3696 | 1.523 / 75.00 | plane plate |
| 6 | infinity | 0.0547 | air |  |
| 7 | infinity | 0.0805 | air | stop |
| 8 | -1.3843 | 0.6377 | 1.84666 / 23.78 |  |
| 9 | -1.328 | 0.0454 | air |  |
| 10 | 3.1708 | 0.8531 | 1.72916 / 54.68 |  |
| 11 | -1.0147 | 0.3451 | 1.92286 / 18.90 |  |
| 12 | -3.1859 | 0.1151 | air |  |
| 13 | 2.5296 | 0.5493 | 1.755 / 52.32 |  |
| 14 | 9.7889 | 0.6041 | air |  |
| 15 | infinity | 0.4483 | 1.51633 / 64.14 | plane plate |
| 16 | infinity | 0.4025 | 1.5051 / 63.26 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.1119E-02 | -3.0314E-02 | 2.4111E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.832 | mm | 0.00333 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
