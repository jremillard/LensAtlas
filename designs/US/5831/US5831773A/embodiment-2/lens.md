# Zoom lens, 12 elements, 0.92706 to 1.73881 mm, f/3.6 to 5.78

- lens: US5831773A/embodiment-2
- source: US5831773A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.92706 to 1.73881
- f_number: 3.6 to 5.78
- half_field_deg: 53.5 to 36.93
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 0.92706 to 1.73881 mm at f/3.6 to 5.78, with a half field of 53.5 to
36.93 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d2 | d9 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 3.6 | 53.5 | 0.68895 | 1.66598 | 2.30179 |
| 2 | 1.49254 | infinity | not given | not given | 0.68895 | 0.4274 | 2.98884 |
| 3 | 1.73881 | infinity | 5.78 | 36.93 | 0.68895 | 0.07124 | 3.33236 |
| 4 | 0.97445 | 27.9031 | not given | not given | 0.77448 | 1.66598 | 2.302185 |
| 5 | 1.4555 | 42.6792 | not given | not given | 0.74626 | 0.4274 | 2.989138 |
| 6 | 1.696 | 50.0672 | not given | not given | 0.73814 | 0.07124 | 3.332611 |
| 7 | 0.92706 | 7.9031 | not given | not given | 0.94556 | 1.66598 | 2.306009 |
| 8 | 1.3866 | 12.8284 | not given | not given | 0.86088 | 0.4274 | 2.992903 |
| 9 | 1.6164 | 15.2911 | not given | not given | 0.83653 | 0.07124 | 3.336355 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6625 | 0.1269 | 1.86994 / 39.82 | element 1 |
| 2 | 1.1067 | d2 | air | asphere |
| 3 | 3.2902 | 0.1343 | 1.79631 / 40.9 | element 2 |
| 4 | 1.8964 | 0.2239 | air |  |
| 5 | 5.7001 | 0.1194 | 1.840421 / 43.35 | element 3 |
| 6 | 1.1584 | 0.4104 | 1.51454 / 54.55 | element 4 |
| 7 | 2.4099 | 0.0075 | air |  |
| 8 | 1.7729 | 0.3731 | 1.804581 / 25.5 | element 5 |
| 9 | -67.6085 | d9 | air |  |
| 10 | 1.7889 | 0.2239 | 1.51823 / 58.9 | element 6 |
| 11 | -47.24 | 0.0075 | air |  |
| 12 | 1.7702 | 0.1866 | 1.51823 / 58.9 | element 7 |
| 13 | 7.3044 | 0.1119 | air |  |
| 14 | infinity | 0.2598 | air | stop |
| 15 | 456.5432 | 0.5224 | 1.51454 / 54.55 | element 8 |
| 16 | -0.8477 | 0.0746 | 1.79631 / 40.9 | element 9 |
| 17 | 6.4833 | 0.0597 | air |  |
| 18 | -7.9453 | 0.0746 | 1.79504 / 28.56 | element 10 |
| 19 | 1.3662 | 0.3731 | 1.51823 / 58.9 | element 11 |
| 20 | -1.36 | 0.0075 | air |  |
| 21 | 8.5095 | 0.1716 | 1.51823 / 58.9 | element 12 |
| 22 | -2.0169 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8853 | 2.2969E-02 | 3.7781E-03 | -4.5488E-03 | 3.9783E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.30179 | mm | 0.004 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.98884 | mm | 0.004 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.33236 | mm | 0.004 | printed | TABLE 2 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.30226 | mm | 0.003 | printed | TABLE 2 in text.md |
| image_5 | image distance from the last surface | position 5 | 2.9893 | mm | 0.003 | printed | TABLE 2 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.33283 | mm | 0.003 | printed | TABLE 2 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.30608 | mm | 0.003 | printed | TABLE 2 in text.md |
| image_8 | image distance from the last surface | position 8 | 2.99306 | mm | 0.003 | printed | TABLE 2 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.33657 | mm | 0.003 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the flare stop at position 2 is printed as 2.79496. Used here: 2.76496. The near
  setting of the same focal length has 2.76542, and with it the image distance agrees with the
  trace.
- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.03333, -0.03333, -0.03333, -0.1, -0.1, -0.1)
  are 1 to 6 percent smaller than those of the trace; the printed image distances agree with the
  trace.
- A flare stop that moves by itself is -0.01492, 0.22388 and 0.37314 behind surface 22 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.
