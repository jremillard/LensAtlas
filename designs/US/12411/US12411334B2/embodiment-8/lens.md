# Headset eyepiece, 3 elements, 18.19 mm

- lens: US12411334B2/embodiment-8
- source: US12411334B2
- example: Embodiment 8, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.19
- f_number: not given
- half_field_deg: 28.855
- wavelength_um: 0.55
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and eight aspheric surfaces and three conic surfaces. The focal length is 18.19 mm,
with a half field of 28.855 degrees. The light is reflected twice between a half mirror and a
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
- Half field: 28.855 degrees.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | even asphere | 34.173 | 6.274 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | 42.937 | 4.857 | air |  |
| 4 | even asphere | 110.714 | 2.135 | 1.544 / 55.9 | element 2 |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 8 | sphere | infinity | 1.89 | air |  |
| 9 | even asphere | 129.3 | 7.063 | 1.544 / 55.9 | element 3 |
| 10 | even asphere | -68.753 | -7.063 | mirror | half mirror |
| 11 | even asphere | 129.3 | -1.89 | air |  |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 14 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 15 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 16 | sphere | infinity | 1.89 | air |  |
| 17 | even asphere | 129.3 | 7.063 | 1.544 / 55.9 | element 3, passed again |
| 18 | even asphere | -68.753 | 2.28 | air |  |
| 19 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 20 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.3525 | -6.9119E-06 | -4.9302E-08 | -8.7928E-11 | -6.0233E-13 | -1.6016E-15 | 1.8562E-17 | -8.8664E-20 |
| 3 | -7.5221 | -7.6849E-06 | -2.7343E-08 | -1.0237E-10 | -2.354E-13 | -2.0726E-17 | 1.6676E-18 | -4.9534E-21 |
| 4 | -17.631 | -7.9976E-08 | 1.1354E-08 | 9.2473E-12 | -1.2075E-14 | -5.7442E-17 | -1.3546E-19 | 3.1761E-22 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -30.407 | -1.4962E-06 | -8.2575E-10 | -7.7597E-14 | 4.5237E-15 | -1.8839E-18 | -4.6076E-20 | 3.2783E-22 |
| 10 | -1.105 | 3.5987E-07 | 1.0984E-09 | 2.3102E-12 | 1.7381E-15 | 2.8049E-18 | 1.3546E-20 | 2.7089E-23 |
| 11 | -30.407 | -1.4962E-06 | -8.2575E-10 | -7.7597E-14 | 4.5237E-15 | -1.8839E-18 | -4.6076E-20 | 3.2783E-22 |
| 17 | -30.407 | -1.4962E-06 | -8.2575E-10 | -7.7597E-14 | 4.5237E-15 | -1.8839E-18 | -4.6076E-20 | 3.2783E-22 |
| 18 | -1.105 | 3.5987E-07 | 1.0984E-09 | 2.3102E-12 | 1.7381E-15 | 2.8049E-18 | 1.3546E-20 | 2.7089E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.19 | mm | 0.09 | printed | Table 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.55 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- A distant object is imaged 0.4 mm behind the display, because the picture is seen at a distance of
  about 0.75 m. The patent does not print this distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
