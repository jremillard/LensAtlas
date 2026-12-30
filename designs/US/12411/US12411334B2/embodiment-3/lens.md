# Headset eyepiece, 3 elements, 19.78 mm

- lens: US12411334B2/embodiment-3
- source: US12411334B2
- example: Embodiment 3, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.78
- f_number: not given
- half_field_deg: 26.025
- wavelength_um: 0.55
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and four aspheric surfaces and four conic surfaces. The focal length is 19.78 mm,
with a half field of 26.025 degrees. The light is reflected twice between a half mirror and a
reflective polarizer, so the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 10 mm diameter at the stop.
- Half field: 26.025 degrees.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | even asphere | 24.533 | 5.875 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | 126.787 | 4.805 | air |  |
| 4 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 7 | sphere | infinity | 4.413 | 1.544 / 55.9 | element 2 |
| 8 | sphere | -36.214 | 1.891 | 1.645 / 23.4 | element 3 |
| 9 | even asphere | -72.358 | -1.891 | mirror | half mirror |
| 10 | sphere | -36.214 | -4.413 | 1.544 / 55.9 | element 2, passed again |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 4.413 | 1.544 / 55.9 | element 2, passed again |
| 16 | sphere | -36.214 | 1.891 | 1.645 / 23.4 | element 3, passed again |
| 17 | even asphere | -72.358 | 6.516 | air |  |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 19 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.894 | 6.6598E-05 | -7.5449E-07 | 4.3204E-09 | -2.0618E-11 | -1.059E-13 | 1.0188E-15 | 2.0165E-19 | 7.1422E-22 | -2.0311E-22 |
| 3 | 90 | -5.093E-05 | -1.6412E-07 | -5.4893E-10 | -2.611E-12 | -8.4544E-15 | 7.4121E-18 | 7.1377E-19 | 6.5305E-23 | -5.0571E-23 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 5.2297E-06 | 1.7442E-08 | -8.2624E-12 | 2.7055E-13 | -1.0573E-15 | 9.4549E-19 | -1.2703E-20 | 0 | 0 |
| 17 | 0 | 5.2297E-06 | 1.7442E-08 | -8.2624E-12 | 2.7055E-13 | -1.0573E-15 | 9.4549E-19 | -1.2703E-20 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.78 | mm | 0.09 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.55 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- The light passes each face up to three times, so the values must be the same each time. The text
  prints other ones for the material of surface 16 (1.544 / 55.9). The file has the value of the
  first pass everywhere, and only that gives the printed focal length.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- A distant object is imaged 0.5 mm behind the display, because the picture is seen at a distance of
  about 0.75 m. The patent does not print this distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
