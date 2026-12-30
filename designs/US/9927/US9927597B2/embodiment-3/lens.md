# Phone lens, 6 elements, 2.0587 mm, f/2.4

- lens: US9927597B2/embodiment-3
- source: US9927597B2
- example: Embodiment 3, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.0587
- f_number: 2.4
- half_field_deg: 64.405
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 2.0587 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.405 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.8542 | 0.35 | 1.547 / 56.071 | asphere |
| 2 | -4.2334 | 0.1226 | air | asphere |
| 3 | 2.9153 | 0.3 | 1.587 / 35.09 | asphere |
| 4 | 14.155 | 0.1572 | air | asphere |
| 5 | infinity | 0.0462 | air | stop |
| 6 | 5.273 | 0.4215 | 1.547 / 56.071 | asphere |
| 7 | -1.4293 | 0.1009 | air | asphere |
| 8 | -4.7357 | 0.2 | 1.658 / 21.521 | asphere |
| 9 | 3.3134 | 0.2216 | air | asphere |
| 10 | -3.1376 | 0.7333 | 1.547 / 56.071 | asphere |
| 11 | -0.6929 | 0.0467 | air | asphere |
| 12 | 1.1899 | 0.35 | 1.538 / 55.801 | asphere |
| 13 | 0.5012 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.64 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -13.8794 | 7.34E-02 | -6.21E-02 | 3.56E-02 | -1.06E-02 |
| 2 | -161.055 | 1.084E-01 | -1.299E-01 | 2.2E-02 | 1.211E-01 |
| 3 | -18.0329 | -1.281E-01 | -6.616E-01 | 9.176E-01 | -2.615E-01 |
| 4 | -364.6797 | -3.015E-01 | -6.27E-02 | -3.804E-01 | 3.0666E+00 |
| 6 | 69.6713 | -2.09E-01 | -5.693E-01 | 1.97E-01 | -3.6454E+00 |
| 7 | -11.2462 | -5.651E-01 | -4.37E-01 | 1.2403E+00 | -1.9586E+00 |
| 8 | 34.8331 | -3.289E-01 | -1.3568E+00 | 3.5877E+00 | -1.4823E+00 |
| 9 | 4.774 | -2.502E-01 | -3.407E-01 | 1.1122E+00 | -1.3084E+00 |
| 10 | -4.9483 | 1.285E-01 | -7.79E-02 | 7.95E-02 | 6.48E-02 |
| 11 | -0.7923 | 4.626E-01 | -4.761E-01 | 4.229E-01 | -6.32E-02 |
| 12 | -15.6051 | -1.581E-01 | 4.04E-02 | 6E-03 | -1.7E-03 |
| 13 | -3.8756 | -1.732E-01 | 1.036E-01 | -4.57E-02 | 1.1E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.0587 | mm | 0.00823 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 128.81 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
