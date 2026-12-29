# Projection lens for a television tube, 141 mm

- lens: US5642229A/embodiment-6
- source: US5642229A
- example: Embodiment 6 (Tables 12 and 13), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi Electric, from the patent "Projection lens unit". It
throws the picture of a bright one-color tube on a large screen. It has eight lenses in three
groups, two of them negative lenses at the tube. Their distance is changed for other screen sizes.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2833.533 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.016 | 12 | 1.4920 / 55.4 | asphere |
| 2 | 185.293 | 27.448 | air | asphere |
| 3 | -266.803 | 7.788 | 1.5891 / 61.3 |  |
| 4 | -6147.631 | 10.803 | air |  |
| 5 | 184.97 | 22.449 | 1.5891 / 61.3 |  |
| 6 | -329.083 | 22.054 | air |  |
| 7 | 216.933 | 17.285 | 1.5891 / 61.3 |  |
| 8 | -1145.554 | 1.37 | air |  |
| 9 | 358.575 | 10.5 | 1.4920 / 55.4 | asphere |
| 10 | 3978.622 | 46.156 | air | asphere |
| 11 | 135.88 | 6.3 | 1.4920 / 55.4 | asphere |
| 12 | 217.847 | 23.244 | air | asphere |
| 13 | -72.602 | 4 | 1.5168 / 64.2 |  |
| 14 | -87.095 | 10 | air |  |
| 15 | -80 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.006105 | 1.44901E-08 | 3.95718E-12 | 3.15827E-15 | -1.70632E-18 |
| 2 | 2.413907 | 2.39421E-07 | 2.70453E-11 | 5.46727E-15 | -1.73278E-18 |
| 9 | -50 | -5.83927E-09 | 3.58727E-12 | 4.92108E-16 | -4.81558E-19 |
| 10 | -50 | -3.25849E-07 | 4.15693E-11 | -4.18493E-15 | -2.87506E-20 |
| 11 | -2.406621 | -8.01201E-07 | -1.68711E-10 | -1.17728E-13 | 3.5939E-17 |
| 12 | -1.525986 | -6.11013E-07 | -2.91364E-10 | -5.88215E-14 | 2.45681E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |
| p1_over_p0 | power of the first lens divided by the power of the whole lens | paraxial | 0.124 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the power of the last lens divided by that of the lens before it, 5.169. It
  comes out when the last lens is taken with the liquid.
- Focal length: not printed. The table gives 141.0 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
