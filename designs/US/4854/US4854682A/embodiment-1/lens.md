# Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4

- lens: US4854682A/embodiment-1
- source: US4854682A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101.3
- f_number: 4.66 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high vari-focal ratio zoom lens
system". It has 12 elements and 1 aspheric surface. The focal length is 39.4 to 101.3 mm at f/4.66
to 6.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.4 | 4.66 | 2.624 | 17.944 | 10.00077 |
| 2 | 63 | not given | 10.914 | 9.655 | 28.40397 |
| 3 | 101.3 | 6.4 | 17.295 | 3.274 | 56.69463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.889 | 1.1 | 1.834 / 37.16 | element 1 |
| 2 | 30.1004 | 1.1929 | air |  |
| 3 | 41.0726 | 3.755 | 1.603 / 65.48 | element 2 |
| 4 | 164.0961 | 0.8152 | air |  |
| 5 | 28.883 | 5.0221 | 1.55232 / 63.75 | element 3 |
| 6 | -84.7169 | d6 | air |  |
| 7 | -31.0336 | 1.4108 | 1.7725 / 49.66 | element 4 |
| 8 | 27.5058 | 0.7541 | air |  |
| 9 | 33.4838 | 2.4277 | 1.80518 / 25.43 | element 5 |
| 10 | -139.2822 | 2.0001 | air |  |
| 11 | 685.4571 | 1.9357 | 1.49216 / 57.5 | element 6, asphere |
| 12 | 589.1345 | 4.7095 | air |  |
| 13 | infinity | 3.6127 | air | stop |
| 14 | -158.6518 | 2.8708 | 1.64769 / 33.8 | element 7 |
| 15 | -33.5211 | 0.5884 | air |  |
| 16 | 33.9317 | 3.6336 | 1.61484 / 51.17 | element 8 |
| 17 | -34.195 | 1.1673 | air |  |
| 18 | -21.7035 | 1.5578 | 1.74 / 28.29 | element 9 |
| 19 | 29.3148 | 0.8678 | air |  |
| 20 | 38.8101 | 4.4137 | 1.60311 / 60.7 | element 10 |
| 21 | -20.8925 | d21 | air |  |
| 22 | -28.5281 | 3.6141 | 1.7847 / 26.22 | element 11 |
| 23 | -17.7328 | 1.7611 | air |  |
| 24 | -17.038 | 1.8 | 1.7725 / 49.66 | element 12 |
| 25 | 156.7633 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.5997E-07 | 3.3793E-08 | -3.7304E-10 | -2.6812E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no index for element 5 (ν = 25.43). It is 1.80518, as in Embodiments 2, 4 and 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
