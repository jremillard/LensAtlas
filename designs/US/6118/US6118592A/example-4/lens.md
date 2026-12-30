# Zoom lens, 12 elements, 5.1 to 48.7 mm, f/2.9 to 4.1

- lens: US6118592A/example-4
- source: US6118592A
- example: Example 4 (table 4) in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.9 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.9 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d15 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.9 | 0.5 | 11.95 | 0.1 | 0.1 | 3.547399 |
| 2 | 16 | 3.95 | 12.2 | 4.45 | 1.73 | 1.5 | 7.21632 |
| 3 | 48.7 | 4.1 | 25.33 | 0.5 | 2.27 | 2.51 | 6.656855 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.256 | 0.6 | 1.848976 / 33.14 | element 1 |
| 2 | 24.009 | 2.5 | 1.48749 / 70.44 | element 2 |
| 3 | -148.204 | 0.27 | air |  |
| 4 | 21.665 | 2.1 | 1.611757 / 58.21 | element 3 |
| 5 | 103.583 | d5 | air |  |
| 6 | -50.965 | 2 | 1.48749 / 70.44 | element 4, asphere |
| 7 | 9.858 | 1.4 | air | asphere |
| 8 | -7.07 | 0.6 | 1.7545 / 51.57 | element 5 |
| 9 | 11.644 | 0.87 | 1.7985 / 22.6 | element 6 |
| 10 | -413.642 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.401 | 2.83 | 1.660032 / 55.45 | element 7 |
| 13 | -12.17 | 0.1 | air |  |
| 14 | -35.405 | 0.81 | 1.836876 / 31.24 | element 8, asphere |
| 15 | 5.191 | d15 | air | asphere |
| 16 | 4.187 | 3.42 | 1.502624 / 60.53 | element 9 |
| 17 | 9.593 | 0.62 | air |  |
| 18 | 86.461 | 1.04 | 1.749313 / 24.3 | element 10, asphere |
| 19 | -16.471 | d19 | air | asphere |
| 20 | 16.938 | 0.6 | 1.814656 / 26.57 | element 11 |
| 21 | 5.209 | 1.68 | air |  |
| 22 | 5.845 | 1.18 | 1.48749 / 70.44 | element 12 |
| 23 | 50.689 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.6707E-03 | -7.2678E-05 | 3.8164E-06 | -9.7108E-08 | 1.3849E-09 |
| 7 | 0 | 2.1363E-03 | -7.2211E-05 | 1.3967E-05 | -2.1014E-06 | 1.7922E-07 |
| 14 | 0 | -2.1116E-03 | 3.3909E-06 | 1.5548E-05 | -2.106E-06 | 4.4257E-08 |
| 15 | 0 | 8.64E-04 | 1.2827E-04 | 3.1963E-05 | -1.2613E-06 | -2.3114E-08 |
| 18 | 0 | -2.8615E-03 | -3.4293E-04 | 2.5942E-05 | -4.1886E-07 | -7.268E-09 |
| 19 | 0 | -1.6348E-03 | -1.9588E-04 | 2.5465E-05 | 3.9059E-07 | 3.8164E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Example 4 (table 4) in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Example 4 (table 4) in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | Example 4 (table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 17.938 for the radius of surface 20. It is 16.938: with it all three focal
  lengths follow to 4 digits. As printed they are 1.5 to 2.3 % long.
- Two signs of aspheric terms are wrong in the patent. A4 of surface 14 is printed +0.21116E-2 and
  is taken as negative. A8 of surface 19 is printed -0.25465E-4 and is taken as positive. With both
  changes the light is sharp to a few micrometres over the whole field at all three focal lengths.
  As printed, and with only one of the changes, no picture is formed. The printed values of
  condition (8) are negative for surface 14 and positive for surface 19, which agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
