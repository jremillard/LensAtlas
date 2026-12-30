# Wide-angle projection lens with a Fresnel lens, 12 and 15 times

- lens: US5946144A/example-3
- source: US5946144A
- example: Example 3, TABLES 5 and 6 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99047 to 1
- magnification: -0.0833 to -0.0667
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 9
elements and 7 aspheric surfaces. The focal length is 0.99047 to 1 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d6 | d15 | d19 |
|---|---|---|---|---|---|
| 1 | 1 | 10.701 | 0.2347 | 2.0114 | -0.005156822 |
| 2 | 0.99047 | 13.5559 | 0.2499 | 1.9796 | 0.006317185 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8283 | 0.2225 | 1.4902 / 57.8 | element 1, asphere |
| 2 | 0.9936 | 0.6604 | air | asphere |
| 3 | 1.758 | 0.1205 | 1.6315 / 57.2 | element 2 |
| 4 | 0.7648 | 0.8367 | air |  |
| 5 | 3.6034 | 0.1761 | 1.5836 / 30.3 | element 3, asphere |
| 6 | -3.1815 | d6 | air | asphere |
| 7 | infinity | 0.4942 | air |  |
| 8 | -1.4393 | 0.0806 | 1.491 / 57.6 | element 4, asphere |
| 9 | -1.4916 | 0.0343 | air | asphere |
| 10 | 19.3166 | 0.3522 | 1.5068 / 64.7 | element 5 |
| 11 | -1.0307 | 0.0037 | air |  |
| 12 | -3.5565 | 0.0927 | 1.8467 / 23.9 | element 6 |
| 13 | 2.484 | 0.0065 | air |  |
| 14 | 2.4532 | 0.4037 | 1.5824 / 61.8 | element 7 |
| 15 | -1.5715 | d15 | air |  |
| 16 | infinity | 0.0371 | 1.4902 / 57.8 | element 8 |
| 17 | -1.8232 | 0.1854 | air | asphere |
| 18 | infinity | 0.0556 | 1.5163 / 64.1 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.041E-01 | -9.255E-02 | 3.633E-02 | -5.818E-03 |
| 2 | 0 | 2.495E-01 | 3.374E-02 | -3.123E-02 | 8.09E-02 |
| 5 | 0 | -1.799E-02 | -7.938E-03 | -5.907E-03 | 7.692E-02 |
| 6 | 0 | -7.556E-02 | -4.197E-02 | 7.27E-02 | -4.669E-04 |
| 8 | 0 | -6.891E-02 | -9.761E-02 | -1.095E-01 | -7.635E-02 |
| 9 | 0 | 2.417E-01 | 1.5567E-01 | -6.534E-02 | -8.228E-02 |
| 17 | -7.8492 | -4.112E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3, TABLES 5 and 6 in text.md |
| m_1 | magnification | position 1 | -0.08333 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| m_2 | magnification | position 2 | -0.06667 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 6 |  | -5.29 | mm | 0.0423 | printed | text of Example 3 in text.md, F_1/F |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens, so between surfaces 6 and 7, but
  does not print the distance.
- All lengths are divided by the focal length at 12 times.
- The light is traced from the enlarged side, the screen, to the small side.
- The distance of the screen is not printed. It is chosen so that the picture is 12 or 15 times
  smaller than the screen; the sharp image then lies on the last surface, within 0.01.
- Surface 16 to 17 is a Fresnel lens. The patent gives it as a lens with an ordinary curved face,
  and so does this file.
- The table was read by an AI from the text of the patent and traced before it was taken.
