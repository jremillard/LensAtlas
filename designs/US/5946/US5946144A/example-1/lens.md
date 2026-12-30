# Wide-angle projection lens with a Fresnel lens, 12 and 15 times

- lens: US5946144A/example-1
- source: US5946144A
- example: Example 1, TABLES 1 and 2 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99034 to 1
- magnification: -0.0833 to -0.0667
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 11
elements and 7 aspheric surfaces. The focal length is 0.99034 to 1 mm. The table gives 2 positions.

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

| position | focal length | object distance | d6 | d18 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 10.2233 | 0.6815 | 2.2427 | 0.005039973 |
| 2 | 0.99034 | 13.0731 | 0.7155 | 2.2196 | 0.006942287 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9423 | 0.248 | 1.4902 / 57.8 | element 1, asphere |
| 2 | 1.3713 | 1.1393 | air | asphere |
| 3 | 8.7572 | 0.1344 | 1.5163 / 54.1 | element 2 |
| 4 | 1.6803 | 1.0386 | air |  |
| 5 | 2.597 | 0.1964 | 1.5836 / 30.3 | element 3, asphere |
| 6 | 21.2455 | d6 | air | asphere |
| 7 | infinity | 0.1563 | air |  |
| 8 | -1.2598 | 0.0899 | 1.491 / 57.6 | element 4, asphere |
| 9 | -1.5424 | 0.0588 | air | asphere |
| 10 | -1.7888 | 0.0724 | 1.6338 / 58.9 | element 5 |
| 11 | -20.8276 | 0.0041 | air |  |
| 12 | -76.4228 | 0.3035 | 1.6411 / 34.2 | element 6 |
| 13 | -1.0117 | 0.0041 | air |  |
| 14 | -382.3946 | 0.3824 | 1.5368 / 63.6 | element 7 |
| 15 | -1.1065 | 0.0041 | air |  |
| 16 | -1.3386 | 0.1038 | 1.8467 / 23.9 | element 8 |
| 17 | 4.5533 | 0.4066 | 1.6285 / 60.1 | element 9 |
| 18 | -1.5795 | d18 | air |  |
| 19 | infinity | 0.0413 | 1.4902 / 57.8 | element 10 |
| 20 | -1.7086 | 0.2067 | air | asphere |
| 21 | infinity | 0.062 | 1.5163 / 64.1 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.017E-02 | -2.765E-02 | 5.868E-03 | -3.679E-04 |
| 2 | 0 | 7.947E-02 | 7.336E-03 | -3.549E-02 | 1.378E-02 |
| 5 | 0 | -3.382E-02 | 5.365E-03 | -2.235E-02 | 4.393E-02 |
| 6 | 0 | -1.089E-02 | 4.016E-03 | 8.496E-03 | -7.78E-03 |
| 8 | 0 | 3.967E-02 | -2.292E-01 | -5.579E-02 | -1.381E-02 |
| 9 | 0 | 4.012E-01 | 1.848E-01 | -3.03E-02 | -3.589E-02 |
| 20 | -7.3426 | -3.7E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1, TABLES 1 and 2 in text.md |
| m_1 | magnification | position 1 | -0.08333 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| m_2 | magnification | position 2 | -0.06667 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 6 |  | -4.62 | mm | 0.037 | printed | text of Example 1 in text.md, F_1/F |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens, so between surfaces 6 and 7, but
  does not print the distance.
- All lengths are divided by the focal length at 12 times.
- The light is traced from the enlarged side, the screen, to the small side.
- The distance of the screen is not printed. It is chosen so that the picture is 12 or 15 times
  smaller than the screen; the sharp image then lies on the last surface, within 0.01.
- Surface 19 to 20 is a Fresnel lens. The patent gives it as a lens with an ordinary curved face,
  and so does this file.
- The table was read by an AI from the text of the patent and traced before it was taken.
