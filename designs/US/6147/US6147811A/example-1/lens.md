# Zoom lens for a document scanner with a diffractive surface, 50 to 77.72 mm

- lens: US6147811A/example-1
- source: US6147811A
- example: First Numerical Example in text.md
- type: image scanner lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50 to 77.72
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups in a document scanner. It images a page at 0.19 to 0.38 times its size
on a line sensor. The rear face of the last lens before the stop carries fine diffractive rings
against the color error. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at the e line (546.07 nm), as the values of the glasses show; the patent
  does not say it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the e line
  (546.07 nm), first order, so in radians 2π φ / 0.00054607. At another wavelength λ the path is φ λ
  / 546.07 nm. A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: 10 mm diameter at the stop.
- Field: not given in the text.
- Image plane: surface 17, the rear face of the cover glass.

| position | focal length | magnification | object distance | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 50 | -0.1889 | 275.55 | 25.07 | 20.83 | 35.52 |
| 2 | 63.88 | -0.2659 | 275.05 | 10.13 | 18.07 | 53.72 |
| 3 | 77.72 | -0.3779 | 263.95 | 0.8 | 16.75 | 75.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -489.264 | 1.8 | 1.80811 / 46.6 | element 1 |
| 2 | 38.804 | 9.38 | air |  |
| 3 | 45.608 | 3 | 1.85501 / 23.9 | element 2 |
| 4 | 74.964 | d4 | air |  |
| 5 | 38.227 | 5.41 | 1.60548 / 60.7 | element 3 |
| 6 | -90.519 | 3.62 | air |  |
| 7 | 36.15 | 6.5 | 1.81077 / 41 | element 4 |
| 8 | 417.475 | 0.97 | air |  |
| 9 | -82.841 | 6.5 | 1.85501 / 23.9 | element 5 |
| 10 | 40.881 | 1.84 | air | diffractive |
| 11 | infinity | d11 | air | stop |
| 12 | 257.819 | 5.37 | 1.73427 / 40.6 | element 6 |
| 13 | -59.578 | 3.12 | air | asphere |
| 14 | -19.262 | 1.8 | 1.59143 / 61.2 | element 7 |
| 15 | -30.8 | d15 | air |  |
| 16 | infinity | 0.7 | 1.51825 / 64.2 | element 8 |
| 17 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -9.76722E-07 | -4.1671E-09 | -7.64856E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -1.89488E-04 | 1.84888E-07 | -2.53032E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | First Numerical Example in text.md |
| f_2 | focal length | position 2 | 63.88 | mm | 0.2 | printed | First Numerical Example in text.md |
| f_3 | focal length | position 3 | 77.72 | mm | 0.2 | printed | First Numerical Example in text.md |
| g1 | focal length, group 1 (surfaces 1 to 4) |  | -73.514 | mm | 0.03 | printed | First Numerical Example |
| g2 | focal length, group 2 (surfaces 5 to 11) |  | 46.142 | mm | 0.09 | printed | First Numerical Example |
| g3 | focal length, group 3 (surfaces 12 to 15) |  | 221.92 | mm | 0.1 | printed | First Numerical Example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the phase is not in the text. The sister patent US6542301B1 prints it: path in mm,
  positive with the light. The coefficients are printed for the d line (587.56 nm): with them scaled
  to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of the whole lens and of the
  second group (46.142) follow, and the image lies on the printed plane within 0.03 mm at all
  settings. Divide by 0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. An earlier version of this file had other distances, because it took the phase for the e
  line.
- The focal length of position 2 is printed 63.58. The sister patent US6542301B1 prints 63.88 for the
  same lens, and the table gives 63.87, so 63.88 is used.
- The aperture given is that of position 1. The effective F-number at the sensor is 6.08 at all settings; the stop diameters are 10.0, 12.5
  and 15.84 mm. The text joins them to ".phi.15.84".
- The table was read by an AI from the text of the patent and traced before it was taken.
