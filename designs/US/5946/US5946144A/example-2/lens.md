# Wide-angle projection lens with a Fresnel lens, 12 and 15 times

- lens: US5946144A/example-2
- source: US5946144A
- example: Example 2, TABLES 3 and 4 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.98923 to 1
- magnification: -0.0833 to -0.0667
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 11
elements and 7 aspheric surfaces. The focal length is 0.98923 to 1 mm. The table gives 2 positions.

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
| 1 | 1 | 10.1907 | 0.6884 | 2.4801 | -0.00791552 |
| 2 | 0.98923 | 13.0248 | 0.7237 | 2.4514 | -0.0007071563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0077 | 0.242 | 1.4902 / 57.8 | element 1, asphere |
| 2 | 1.3495 | 1.1381 | air | asphere |
| 3 | 15.505 | 0.1311 | 1.5163 / 64.1 | element 2 |
| 4 | 1.6147 | 1.2971 | air |  |
| 5 | 2.6615 | 0.1916 | 1.5836 / 30.3 | element 3, asphere |
| 6 | 28.4349 | d6 | air | asphere |
| 7 | infinity | 0.1477 | air |  |
| 8 | -1.232 | 0.0877 | 1.491 / 57.6 | element 4, asphere |
| 9 | -1.5055 | 0.0599 | air | asphere |
| 10 | -1.6445 | 0.0706 | 1.6227 / 60.3 | element 5 |
| 11 | -36.3769 | 0.004 | air |  |
| 12 | 69.6913 | 0.2876 | 1.6477 / 33.7 | element 6 |
| 13 | -0.9981 | 0.0041 | air |  |
| 14 | 181.1857 | 0.3608 | 1.49 / 63.9 | element 7 |
| 15 | -1.0563 | 0.004 | air |  |
| 16 | -1.2864 | 0.1008 | 1.8467 / 23.9 | element 8 |
| 17 | 4.8851 | 0.3866 | 1.5808 / 61.9 | element 9 |
| 18 | -1.418 | d18 | air |  |
| 19 | infinity | 0.0403 | 1.4902 / 57.8 | element 10 |
| 20 | -1.7569 | 0.2016 | air | asphere |
| 21 | infinity | 0.0605 | 1.5163 / 64.1 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.075E-02 | -3.247E-02 | 7.817E-03 | -5.302E-04 |
| 2 | 0 | 7.457E-02 | 4.371E-03 | -4.559E-02 | 1.934E-02 |
| 5 | 0 | -2.93E-02 | 1.376E-02 | -2.674E-02 | 5.474E-02 |
| 6 | 0 | -1.074E-02 | -3.023E-03 | 1.39E-02 | 1.245E-02 |
| 8 | 0 | 5.086E-02 | -2.55E-01 | -6.525E-02 | -1.61E-02 |
| 9 | 0 | 4.257E-01 | 2.074E-01 | -3.469E-02 | -4.368E-02 |
| 20 | -7.3445 | -3.866E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2, TABLES 3 and 4 in text.md |
| m_1 | magnification | position 1 | -0.08333 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| m_2 | magnification | position 2 | -0.06667 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 6 |  | -4.73 | mm | 0.0378 | printed | text of Example 2 in text.md, F_1/F |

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
