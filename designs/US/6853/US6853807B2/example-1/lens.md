# Zoom lens, 9 elements, 5.1 to 14.7 mm, f/2.24 to 4.1

- lens: US6853807B2/example-1
- source: US6853807B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.7
- f_number: 2.24 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 9 elements and 4 aspheric surfaces. The focal length is 5.1 to 14.7 mm at
f/2.24 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.24 | 12.037 | 2.038 | 2.546 | 1.01145 |
| 2 | 8.9 | 2.98 | 4.771 | 7.101 | 1.749 | 1.015176 |
| 3 | 14.7 | 4.1 | 1 | 13.534 | 0.5 | 1.019624 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.487 | 1 | 1.733922 / 29.35 | element 1 |
| 2 | 10.704 | 3.877 | air |  |
| 3 | infinity | 12.4 | 1.84666 / 23.82 | element 2 |
| 4 | infinity | 1.5 | air |  |
| 5 | 213.855 | 1 | 1.61203 / 52.33 | element 3, asphere |
| 6 | 5.36 | 1.317 | air | asphere |
| 7 | 9.257 | 1.649 | 1.84666 / 23.82 | element 4 |
| 8 | 23.872 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 6.464 | 6.219 | 1.7545 / 51.57 | element 5 |
| 11 | -7.306 | 1 | 1.84666 / 23.82 | element 6 |
| 12 | 33.98 | d12 | air | asphere |
| 13 | -17.735 | 3.475 | 1.5251 / 56.38 | element 7, asphere |
| 14 | -5.8 | d14 | air |  |
| 15 | -10.504 | 1 | 1.48749 / 70.44 | element 8 |
| 16 | -32.714 | 0.109 | air |  |
| 17 | infinity | 2 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.7088362E-04 | -5.9468528E-07 | 1.7670065E-07 | -2.1232398E-10 |
| 6 | 0 | -7.8520204E-04 | -1.8852025E-05 | -2.2264586E-07 | 6.2844746E-09 |
| 12 | 0 | 1.2126439E-03 | 6.8930495E-05 | -2.9394404E-06 | 4.6789735E-07 |
| 13 | 0 | -1.6889906E-03 | 4.1032113E-05 | -6.7973071E-06 | 2.2276351E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.0356 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 14.7 | mm | 0.0588 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon = 1 + K.
- The table of aspheric terms names surfaces 5, 6, 13 and 14. The last two are 12 and 13: surface 12
  has the asterisk of an aspheric surface and 14 has none, and only then the light on the axis is
  sharp, to 0.01 mm instead of about 0.4 mm, at all three positions.
- Surface 1 carries an asterisk in the patent, but no aspheric terms are printed for it. The lens is
  sharp on the axis without them.
- The table does not name the stop. Surface 9 is the only plane surface in air, and the text puts
  the diaphragm in front of the second lens unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
