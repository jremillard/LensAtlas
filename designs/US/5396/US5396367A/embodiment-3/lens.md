# Zoom lens, 10 elements, 4.343 to 42.375 mm, f/1.854 to 2.534

- lens: US5396367A/embodiment-3
- source: US5396367A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.343 to 42.375
- f_number: 1.854 to 2.534
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens assembly". It has
10 elements and 3 aspheric surfaces. The focal length is 4.343 to 42.375 mm at f/1.854 to 2.534. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.343 | 1.854 | not given | 0.8 | 13.26 | 4.826 | 2.01 | 3.382929 |
| 2 | 22.929 | 2.289 | not given | 9.655 | 4.405 | 0.911 | 5.952 | 3.331084 |
| 3 | 42.375 | 2.534 | not given | 12.167 | 1.893 | 3.94 | 2.896 | 3.382209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.597 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 16.852 | 4.9 | 1.58913 / 61.2 | element 2 |
| 3 | -65.769 | 0.12 | air |  |
| 4 | 14.11 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 41.278 | d5 | air |  |
| 6 | 41.278 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 5.056 | 1.91 | air |  |
| 8 | -6.093 | 0.8 | 1.66547 / 55.2 | element 5 |
| 9 | 6.093 | 1.79 | 1.79927 / 24.5 | element 6 |
| 10 | 136.868 | d10 | air |  |
| 11 | 7.357 | 2.8 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -16.959 | 0.94 | air | asphere |
| 13 | 41.776 | 0.7 | 1.80518 / 25.4 | element 8 |
| 14 | 9.653 | d14 | air |  |
| 15 | 7.803 | 1 | 1.79927 / 24.5 | element 9 |
| 16 | 5.4 | 3.1 | 1.5145 / 63.1 | element 10 |
| 17 | -16.243 | d17 | air | asphere |
| 18 | infinity | 4 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.532087 | -1.71823E-04 | -1.45803E-05 | 8.86719E-07 | -3.13821E-08 |
| 12 | -22.5106 | -2.90632E-04 | 2.49169E-06 | 5.30822E-07 | -2.9566E-08 |
| 17 | -15.1435 | 3.10551E-05 | 3.06352E-05 | -1.95928E-06 | 6.39734E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.343 | mm | 0.0174 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.929 | mm | 0.0917 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 42.375 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: the only table of spaces for this embodiment is headed "Object at 2 meters away"
  from the front. The image then stays at the same place, 3.33 to 3.38 behind the last surface.
- With the printed terms the light on the axis is less sharp than in the other embodiments (rms
  radius 0.045 at the wide end). A6 of surface 12 may have the wrong power of ten: with 2.49169E-07
  it would be 0.012, and embodiment 2 has 3.07697E-07 there. The printed value is kept.
