# Zoom lens, 11 elements, 0.92129 to 1.73881 mm, f/4.1

- lens: US5831773A/embodiment-7
- source: US5831773A
- example: TABLE 8 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.92129 to 1.73881
- f_number: 4.1
- half_field_deg: 53.4 to 36.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.92129 to 1.73881 mm at f/4.1, with a half field of 53.4 to 36.85
degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 4.1 | 53.4 | 1.72395 | 2.18755 |
| 2 | 1.49254 | infinity | 4.1 | not given | 0.44207 | 2.86615 |
| 3 | 1.73881 | infinity | 4.1 | 36.85 | 0.07346 | 3.20545 |
| 4 | 0.98223 | 37.9975 | not given | not given | 1.79444 | 2.187776 |
| 5 | 1.466 | 57.699 | not given | not given | 0.48929 | 2.866314 |
| 6 | 1.7079 | 67.5498 | not given | not given | 0.114 | 3.205567 |
| 7 | 0.92129 | 6.4874 | not given | not given | 2.05604 | 2.193349 |
| 8 | 1.3237 | 6.4874 | not given | not given | 0.77416 | 2.879061 |
| 9 | 1.5138 | 6.4874 | not given | not given | 0.40555 | 3.222985 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8201 | 0.1269 | 1.804109 / 46.54 | element 1 |
| 2 | 0.9125 | 1.0448 | air | asphere |
| 3 | -10.1311 | 0.1194 | 1.804109 / 46.54 | element 2 |
| 4 | 1.3851 | 0.3358 | 1.5168 / 64.1 | element 3 |
| 5 | 2.8698 | 0.0666 | air |  |
| 6 | 2.203 | 0.3731 | 1.79504 / 28.56 | element 4 |
| 7 | -11.2006 | d7 | air |  |
| 8 | 1.6431 | 0.209 | 1.58913 / 61.09 | element 5 |
| 9 | -20.2373 | 0.0075 | air |  |
| 10 | 2.7168 | 0.1642 | 1.58913 / 61.09 | element 6 |
| 11 | 6.9593 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | 6.2858 | 0.597 | 1.5168 / 64.1 | element 7 |
| 14 | -0.8644 | 0.2537 | 1.79631 / 40.9 | element 8 |
| 15 | 3.2636 | 0.0522 | air |  |
| 16 | 10.1484 | 0.1306 | 1.80384 / 33.89 | element 9 |
| 17 | 1.3198 | 0.3731 | 1.48749 / 70.41 | element 10 |
| 18 | -1.4804 | 0.0075 | air |  |
| 19 | -20.9301 | 0.2015 | 1.58913 / 61.09 | element 11 |
| 20 | -2.108 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.849 | 4.49E-02 | 1.2657E-02 | 6.2568E-03 | 4.1917E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.18755 | mm | 0.004 | printed | TABLE 8 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.86615 | mm | 0.004 | printed | TABLE 8 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.20545 | mm | 0.004 | printed | TABLE 8 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.1878 | mm | 0.003 | printed | TABLE 8 in text.md |
| image_5 | image distance from the last surface | position 5 | 2.8664 | mm | 0.003 | printed | TABLE 8 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.2057 | mm | 0.003 | printed | TABLE 8 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.19335 | mm | 0.003 | printed | TABLE 8 in text.md |
| image_8 | image distance from the last surface | position 8 | 2.87911 | mm | 0.003 | printed | TABLE 8 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.22306 | mm | 0.003 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.025, -0.025, -0.025, -0.11779, -0.1758,
  -0.20481) are 1 to 6 percent smaller than those of the trace; the printed image distances agree
  with the trace.
- A flare stop that moves by itself is -0.02907, 0.28436 and 0.43362 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.
