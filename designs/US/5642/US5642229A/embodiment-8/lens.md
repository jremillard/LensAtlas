# Projection lens for a television tube, 142.4 mm, F/1.09

- lens: US5642229A/embodiment-8
- source: US5642229A
- example: Embodiment 8 (Tables 16 and 17), in text.md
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

- Object at a distance of 2979.134 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- F-number 1.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.111 | 13.883 | 1.5891 / 61.3 |  |
| 2 | 242.301 | 11.307 | air |  |
| 3 | 861.722 | 4 | 1.4920 / 55.4 | asphere |
| 4 | 245.575 | 54.71 | air | asphere |
| 5 | 149.29 | 25.514 | 1.5891 / 61.3 |  |
| 6 | -326.068 | 17 | air |  |
| 7 | 227.954 | 10.661 | 1.4920 / 55.4 | asphere |
| 8 | 2650.844 | 53.684 | air | asphere |
| 9 | 195.047 | 9.586 | 1.4920 / 55.4 | asphere |
| 10 | 590.907 | 24.224 | air | asphere |
| 11 | -67.664 | 3 | 1.6200 / 36.3 |  |
| 12 | infinity | 11 | 1.3997 | cooling liquid |
| 13 | infinity | 11 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 13.9957 | 9.391E-09 | -8.034E-12 | -2.511E-16 | 7.066E-20 |
| 4 | 7.2491 | 1.297E-07 | -7.643E-12 | 6.216E-16 | -8.627E-20 |
| 7 | 3.8184 | -6.132E-08 | -8.261E-13 | -6.021E-15 | 8.44E-19 |
| 8 | -8.8269 | -1.166E-07 | -2.137E-13 | -2.224E-15 | 6.832E-19 |
| 9 | -8.6052 | -8.375E-07 | 1.575E-10 | -2.366E-13 | 6.846E-17 |
| 10 | 12.439 | -8.929E-07 | 1.214E-10 | -2.262E-13 | 6.555E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 11 | mm | 1.5 | printed | last distance of the table |
| f0_over_f1 | focal length of the whole lens divided by that of the first lens | paraxial | 0.269 |  | 0.002 | printed | text |
| f2_over_f45 | focal length of the second lens divided by that of the fourth and fifth together | paraxial | -2.44 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 142.4 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- F-number: the text gives 1.09 for the embodiments 7 to 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
