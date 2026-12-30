# Zoom lens, 7 elements, 5.893 to 17 mm, f/2.85 to 5.27

- lens: US6757111B2/embodiment-3
- source: US6757111B2
- example: Third embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.893 to 17
- f_number: 2.85 to 5.27
- half_field_deg: 30.4 to 11.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 5.893 to 17 mm at f/2.85 to 5.27, with a half field of 30.4 to 11.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.893 | 2.85 | 30.4 | 13.113 | 5.018 | 1.358 | 0.9994043 |
| 2 | 11.44 | 4.12 | 16.2 | 4.855 | 11.307 | 0.958 | 0.9976623 |
| 3 | 17 | 5.27 | 11.05 | 1.483 | 17 | 1.358 | 0.9959867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.368 | 1.4 | 1.80432 / 40.9 | element 1 |
| 2 | 5.683 | 2.3 | air | asphere |
| 3 | 10.056 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | 25.123 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 8.809 | 1.8 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -17.74 | 0.25 | air |  |
| 8 | 5.968 | 2.5 | 1.7859 / 43.9 | element 4 |
| 9 | -11.149 | 0.8 | 1.72825 / 28.3 | element 5 |
| 10 | 3.348 | d10 | air |  |
| 11 | 17.042 | 2.5 | 1.58323 / 59.5 | element 6 |
| 12 | -15.002 | d12 | air | asphere |
| 13 | infinity | 1.7 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6708342 | 5.744836E-05 | -1.527527E-06 | 1.266336E-07 | -3.326889E-09 |
| 6 | -1.8754729 | -4.108016E-05 | -8.628161E-06 | 1.449087E-06 | -1.167419E-07 |
| 12 | -4.8631148 | -4.226433E-06 | -3.977215E-06 | -1.203615E-07 | 8.33649E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.893 | mm | 0.0236 | printed | Third embodiment in text.md |
| f_2 | focal length | position 2 | 11.44 | mm | 0.0458 | printed | Third embodiment in text.md |
| f_3 | focal length | position 3 | 17 | mm | 0.068 | printed | Third embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes epsilon = 1 + K in its equation; the table here gives K.
- Misprint corrected: D8 is printed as 2.250. With 2.500 the printed thickness of the second lens
  group (5.95 with the stop space) and its focal length 10.638 follow; with 2.250 they are 5.70 and
  11.37.
- The three values of D10 in the table are too small by 0.7 mm (printed 4.318, 10.607, 16.3). With
  0.7 mm more the three printed lengths from surface 1 to surface 12, the three printed focal
  lengths and a fixed place of the image all follow; as printed none of them does.
- The table was read by an AI from the text of the patent and traced before it was taken.
