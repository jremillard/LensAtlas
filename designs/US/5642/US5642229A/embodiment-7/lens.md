# Projection lens for a television tube, 143.3 mm, F/1.09

- lens: US5642229A/embodiment-7
- source: US5642229A
- example: Embodiment 7 (Tables 14 and 15), in text.md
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

- Object at a distance of 2989 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- F-number 1.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.014 | 15.39 | 1.5891 / 61.3 |  |
| 2 | 293.83 | 10 | air |  |
| 3 | 1053.622 | 7.5 | 1.4920 / 55.4 | asphere |
| 4 | 245.079 | 61.148 | air | asphere |
| 5 | 142.628 | 30 | 1.5891 / 61.3 |  |
| 6 | -467.168 | 2.188 | air |  |
| 7 | 229.095 | 14 | 1.4920 / 55.4 | asphere |
| 8 | -99332.211 | 57.974 | air | asphere |
| 9 | 184.337 | 11.499 | 1.4920 / 55.4 | asphere |
| 10 | 598.515 | 25 | air | asphere |
| 11 | -67.887 | 4.3 | 1.6200 / 36.3 |  |
| 12 | infinity | 11 | 1.3997 | cooling liquid |
| 13 | infinity | 11 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 30 | 3.242E-08 | -5.14E-12 | -4.496E-16 | 6.297E-20 |
| 4 | 7.2295 | 1.316E-07 | -3.861E-12 | 9.098E-18 | -2.147E-20 |
| 7 | -2.7705 | -1.888E-08 | -2.249E-13 | -6.435E-15 | 1.093E-18 |
| 8 | 30 | -1.362E-07 | 2.673E-13 | -3.031E-15 | 8.687E-19 |
| 9 | 0.5962 | -8.033E-07 | 1.569E-10 | -1.92E-13 | 5.442E-17 |
| 10 | -30 | -6.749E-07 | 1.316E-10 | -1.97E-13 | 5.54E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 11 | mm | 1.5 | printed | last distance of the table |
| f0_over_f1 | focal length of the whole lens divided by that of the first lens | paraxial | 0.286 |  | 0.002 | printed | text |
| f2_over_f45 | focal length of the second lens divided by that of the fourth and fifth together | paraxial | -2.45 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 143.3 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- F-number: the text gives 1.09 for the embodiments 7 to 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
