# Camera lens, 11 elements, 1 mm, f/1.03

- lens: US4025169A/example-17
- source: US4025169A
- example: Example 17 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.03
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements and 1 aspheric surface. The focal length is 1 mm at f/1.03, with a half field of
25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.37508 | 0.156624 | 1.67758 | element 1 |
| 2 | 1.81527 | 0.229605 | air |  |
| 3 | 5.13335 | 0.251159 | 1.70684 | element 2 |
| 4 | -7.48648 | 0.540079 | air |  |
| 5 | 3.09067 | 0.104627 | 1.78831 | element 3 |
| 6 | 0.98321 | 1.108094 | air |  |
| 7 | -1.05451 | 1.006475 | 1.60156 | element 4 |
| 8 | -1.8955 | 0.046315 | air |  |
| 9 | 7.53207 | 0.493897 | 1.64987 | element 5, asphere |
| 10 | -3.57956 | 0.003475 | air |  |
| 11 | 2.2279 | 0.464257 | 1.57938 | element 6 |
| 12 | 8.61454 | 0.346597 | air |  |
| 13 | 4.03619 | 0.144828 | 1.80797 | element 7 |
| 14 | 1.76905 | 0.327984 | air |  |
| 15 | 25.48305 | 0.118495 | 1.80518 | element 8 |
| 16 | 1.85408 | 0.543889 | 1.49541 | element 9 |
| 17 | -4.65393 | 0.002205 | air |  |
| 18 | 3.29999 | 0.266631 | 1.69932 | element 10 |
| 19 | -139.3801 | 0.002272 | air |  |
| 20 | 2.08234 | 0.382252 | 1.60202 | element 11 |
| 21 | infinity | 1.6703 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 9 | -1 | -1.8682513E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 17 in text.md |
| bf | paraxial focus from the last surface |  | 1.6703 | mm | 0.001 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.970.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- Radius R'8 is printed as +139.3801. Used: -139.3801. With it the focal length and the image
  distance are exactly as printed (1.00000 and 1.6703), as printed they are 1.0195 and 1.7076.
- The index of lens L4a is missing in the description; 1.60156 is taken from the claim.
- The table was read by an AI from the text of the patent and traced before it was taken.
