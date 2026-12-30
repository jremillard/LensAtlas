# Infrared lens, 4 elements, 1.715 mm, f/1.7

- lens: US10288851B2/embodiment-4
- source: US10288851B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.715
- f_number: 1.7
- half_field_deg: 45.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.715 mm at f/1.7, with a
half field of 45.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.084 | air |  |
| 2 | infinity | -0.084 | air | stop |
| 3 | 1.209 | 0.413 | 1.5275 / 56.000 | asphere |
| 4 | 6.778 | 0.253 | air | asphere |
| 5 | -2.035 | 0.498 | 1.6157 / 23.970 | asphere |
| 6 | -0.642 | 0.033 | air | asphere |
| 7 | -0.729 | 0.45 | 1.5275 / 56.000 | asphere |
| 8 | -0.819 | 0.031 | air | asphere |
| 9 | 1.295 | 0.335 | 1.5275 / 56.000 | asphere |
| 10 | 0.525 | 0.673 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.12759 | -1.5372E-02 | -1.648E+00 | 2.1134E+01 | -1.185E+02 | 2.9892E+02 | -2.8863E+02 |
| 4 | -13.726 | 4.1477E-02 | -1.6268E+00 | 5.4651E+00 | -7.2308E+00 | 7.5183E-02 | 1.9301E-01 |
| 5 | 3.7951 | -3.4471E-01 | -4.633E+00 | 2.3093E+01 | -4.9387E+01 | 7.1169E+01 | -5.132E+01 |
| 6 | -0.82829 | 1.8508E-01 | -4.0546E+00 | 2.2044E+01 | -4.2706E+01 | 3.3675E+01 | -6.1222E+00 |
| 7 | -0.25192 | 1.3182E+00 | -9.6431E+00 | 5.3226E+01 | -1.3176E+02 | 1.5705E+02 | -7.3825E+01 |
| 8 | -1.903 | 5.3644E-01 | -3.5034E+00 | 8.6254E+00 | -1.1159E+01 | 7.7735E+00 | -2.2548E+00 |
| 9 | -24.45 | -5.1493E-01 | -5.4604E-01 | 1.8718E+00 | -1.5913E+00 | 5.9132E-01 | -8.3992E-02 |
| 10 | -4.3385 | -4.1283E-01 | 4.094E-01 | -3.4965E-01 | 1.6728E-01 | -3.6484E-02 | 2.5412E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.715 | mm | 0.01029 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5275 in place
  of 1.535, 1.6157 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
