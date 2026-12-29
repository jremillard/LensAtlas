# Projection lens for a television tube, 140 mm

- lens: US5642229A/embodiment-4
- source: US5642229A
- example: Embodiment 4 (Tables 8 and 9), in text.md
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

- Object at a distance of 2842 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.257 | 5.038 | 1.4920 / 55.4 | asphere |
| 2 | 189.665 | 25.374 | air | asphere |
| 3 | -309.769 | 32.929 | 1.5168 / 64.2 |  |
| 4 | -605.036 | 11.951 | air |  |
| 5 | 105.736 | 27 | 1.5891 / 61.3 |  |
| 6 | 1384.415 | 3 | air |  |
| 7 | 406.721 | 13.506 | 1.5168 / 64.2 |  |
| 8 | -514.629 | 20 | air |  |
| 9 | -340.815 | 9.692 | 1.4920 / 55.4 | asphere |
| 10 | -236.8 | 32.625 | air | asphere |
| 11 | 203.886 | 9.596 | 1.4920 / 55.4 | asphere |
| 12 | 550.437 | 18.729 | air | asphere |
| 13 | -68.54 | 4 | 1.5168 / 64.2 |  |
| 14 | -107.278 | 8.061 | air |  |
| 15 | -95 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.367214 | -7.709E-08 | 1.83423E-11 | -1.32171E-15 | -9.20482E-20 |
| 2 | -1.518109 | 2.89377E-08 | 2.96698E-11 | -2.03322E-15 | 1.21392E-19 |
| 9 | 25.199806 | -8.85045E-07 | 4.67624E-11 | -4.70518E-15 | 2.78671E-18 |
| 10 | 10.616916 | -9.67695E-07 | 1.33904E-10 | -1.48055E-14 | 2.58483E-18 |
| 11 | -10.248675 | -1.35128E-06 | -3.40559E-10 | 8.11296E-14 | -2.85785E-17 |
| 12 | -0.178902 | -1.17999E-06 | -4.04064E-10 | 9.37348E-14 | -1.9972E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |
| p1_over_p0 | power of the first lens divided by the power of the whole lens | paraxial | 0.154 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the power of the last lens divided by that of the lens before it, 1.778. It
  comes out when the last lens is taken with the liquid.
- The light on the axis meets less well than in the other embodiments, 25 instead of 6 wavelengths
  at NA 0.4. One wrong digit in an aspheric term, for example of surface 10, would explain it, but
  it cannot be told which one.
- Focal length: not printed. The table gives 140.0 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
