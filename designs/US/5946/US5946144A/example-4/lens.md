# Wide-angle projection lens with a Fresnel lens, 12 and 15 times

- lens: US5946144A/example-4
- source: US5946144A
- example: Example 4, TABLES 7 and 8 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.9939 to 1
- magnification: -0.0833 to -0.0667
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 9
elements and 7 aspheric surfaces. The focal length is 0.9939 to 1 mm. The table gives 2 positions.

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
| 1 | 1 | 10.7921 | 0.207 | 1.8359 | 0.006029929 |
| 2 | 0.9939 | 13.6976 | 0.2239 | 1.8171 | 0.005812849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.103 | 0.1952 | 1.4902 / 57.8 | element 1, asphere |
| 2 | 0.8768 | 0.5236 | air | asphere |
| 3 | 1.3702 | 0.1115 | 1.6669 / 48.9 | element 2 |
| 4 | 0.7297 | 0.7738 | air |  |
| 5 | 6.5647 | 0.1766 | 1.5836 / 30.3 | element 3, asphere |
| 6 | -2.3802 | d6 | air | asphere |
| 7 | infinity | 0.5931 | air |  |
| 8 | -1.5977 | 0.0809 | 1.491 / 57.6 | element 4, asphere |
| 9 | -1.4856 | 0.0038 | air | asphere |
| 10 | -66.9223 | 0.3625 | 1.6236 / 60.2 | element 5 |
| 11 | -1.0789 | 0.0037 | air |  |
| 12 | -2.4235 | 0.0929 | 1.8467 / 23.9 | element 6 |
| 13 | 3.092 | 0.0037 | air |  |
| 14 | 2.9613 | 0.4333 | 1.6284 / 60.1 | element 7 |
| 15 | -1.5784 | d15 | air |  |
| 16 | infinity | 0.0372 | 1.4902 / 57.8 | element 8 |
| 17 | -2.0425 | 0.1859 | air | asphere |
| 18 | infinity | 0.0558 | 1.5163 / 64.1 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.402E-01 | -1.125E-01 | 5.244E-02 | -8.243E-03 |
| 2 | 0 | 2.956E-01 | 5.078E-03 | 1.067E-02 | 1.088E-01 |
| 5 | 0 | -4.879E-02 | -7.411E-02 | -1.287E-02 | 8.48E-02 |
| 6 | 0 | -1.178E-01 | -9.447E-02 | -1.152E-01 | -6.21E-03 |
| 8 | 0 | -1.665E-01 | -5.786E-02 | -1.031E-01 | -7.671E-02 |
| 9 | 0 | 1.515E-01 | 1.975E-01 | -3.521E-02 | -5.718E-02 |
| 17 | -7.9807 | -3.372E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4, TABLES 7 and 8 in text.md |
| m_1 | magnification | position 1 | -0.08333 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| m_2 | magnification | position 2 | -0.06667 | 1 | 0.0005 | printed | D (12 x), D (15 x) in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 6 |  | -5.35 | mm | 0.0428 | printed | text of Example 4 in text.md, F_1/F |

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
