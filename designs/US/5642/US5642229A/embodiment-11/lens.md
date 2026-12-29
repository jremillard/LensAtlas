# Projection lens for a television tube, 135 mm, F/1.09

- lens: US5642229A/embodiment-11
- source: US5642229A
- example: Embodiment 11 (Tables 22 and 23), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.09
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi Electric, from the patent "Projection lens unit". It
throws the picture of a bright one-color tube on a large screen. It has six lenses, some of plastic
with aspheres and some of glass. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2878.186 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- F-number 1.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.981 | 13.314 | 1.5891 / 61.3 |  |
| 2 | 274.345 | 5.267 | air |  |
| 3 | 267.111 | 7.831 | 1.4920 / 55.4 | asphere |
| 4 | 192.922 | 47.464 | air | asphere |
| 5 | 131.218 | 27.155 | 1.5891 / 61.3 |  |
| 6 | -209.889 | 3 | air |  |
| 7 | -357.802 | 14.206 | 1.4920 / 55.4 | asphere |
| 8 | -360.643 | 39.541 | air | asphere |
| 9 | 283.699 | 12 | 1.4920 / 55.4 | asphere |
| 10 | -1821.315 | 31.22 | air | asphere |
| 11 | -62.887 | 3 | 1.6200 / 36.3 |  |
| 12 | infinity | 11 | 1.3997 | cooling liquid |
| 13 | infinity | 11 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.6331 | -9.583E-08 | 2.12E-11 | -2.145E-15 | 3.558E-20 |
| 4 | 4.2858 | -8.683E-08 | 4.186E-11 | -3.158E-15 | 3.689E-19 |
| 7 | 15.3319 | -2.185E-07 | 7.732E-12 | -6.048E-15 | 1.182E-18 |
| 8 | 29.1043 | -3.261E-07 | 7.763E-12 | 5.587E-16 | 1.636E-18 |
| 9 | -8.6605 | -7.521E-07 | -4.867E-11 | -9.721E-14 | 1.868E-17 |
| 10 | -30 | -5.062E-07 | -1.386E-10 | -5.274E-14 | 9.794E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 11 | mm | 1.5 | printed | last distance of the table |
| f0_over_f1 | focal length of the whole lens divided by that of the first lens | paraxial | 0.276 |  | 0.002 | printed | text |
| f2_over_f45 | focal length of the second lens divided by that of the fourth and fifth together | paraxial | -2.97 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 135.0 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- F-number: the text gives 1.09 for the embodiments 7 to 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
