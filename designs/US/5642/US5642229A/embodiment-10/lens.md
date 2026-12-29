# Projection lens for a television tube, 142.7 mm, F/1.09

- lens: US5642229A/embodiment-10
- source: US5642229A
- example: Embodiment 10 (Tables 20 and 21), in text.md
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

- Object at a distance of 2987.261 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number 1.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.442 | 15.428 | 1.5891 / 61.3 |  |
| 2 | 302.415 | 10.548 | air |  |
| 3 | 1931.9 | 2.444 | 1.4920 / 55.4 | asphere |
| 4 | 243.67 | 53.723 | air | asphere |
| 5 | 155.225 | 31.801 | 1.5891 / 61.3 |  |
| 6 | -323.156 | 0.414 | air |  |
| 7 | 214.78 | 18.353 | 1.4920 / 55.4 | asphere |
| 8 | 1573.431 | 57.479 | air | asphere |
| 9 | 210.009 | 11.288 | 1.4920 / 55.4 | asphere |
| 10 | 1020.261 | 21.835 | air | asphere |
| 11 | -67.039 | 5.688 | 1.6200 / 36.3 |  |
| 12 | infinity | 11 | 1.3997 | cooling liquid |
| 13 | infinity | 11 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.8628 | 1.23E-08 | -7.304E-12 | -2.043E-16 | 7.12E-20 |
| 4 | 7.4604 | 1.244E-07 | -6.464E-12 | 5.917E-16 | -7.741E-20 |
| 7 | 2.5481 | -6.974E-08 | 1.782E-12 | -5.095E-15 | 8.943E-19 |
| 8 | 0.3882 | -1.54E-07 | 1.339E-12 | -1.877E-15 | 7.944E-19 |
| 9 | -9.1949 | -8.615E-07 | 1.643E-10 | -2.323E-13 | 6.802E-17 |
| 10 | 30 | -9.108E-07 | 1.219E-10 | -2.194E-13 | 6.44E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 11 | mm | 1.5 | printed | last distance of the table |
| f0_over_f1 | focal length of the whole lens divided by that of the first lens | paraxial | 0.323 |  | 0.002 | printed | text |
| f2_over_f45 | focal length of the second lens divided by that of the fourth and fifth together | paraxial | -2.04 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 142.7 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- F-number: the text gives 1.09 for the embodiments 7 to 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
