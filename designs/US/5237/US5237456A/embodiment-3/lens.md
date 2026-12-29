# Projection lens for a television tube, 134.9 mm

- lens: US5237456A/embodiment-3
- source: US5237456A
- example: Third embodiment, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.03
- magnification: -0.05
- wavelength_um: 0.546
- reading: AI

## Description

A lens for projection television, by Pioneer, from the patent "Projection lens". It throws the
picture of a bright one-color tube on a large screen. Glass and plastic lenses share the work, and a
cemented or close pair of two kinds of glass corrects the colors. The table runs from the screen to
the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm), as the patent says.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2877.1 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number 1.03 (focal length divided by entrance pupil diameter).
- Field: object heights up to 1270.
- Image: surface 15, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.386 | 25.74 | 1.49037 / 58.2 | asphere |
| 2 | 338.825 | 1 | air |  |
| 3 | 76.436 | 6 | 1.49037 / 58.2 | asphere |
| 4 | 77.164 | 26.59 | air |  |
| 5 | -2557.699 | 4 | 1.58557 / 30.0 |  |
| 6 | 69.258 | 31.63 | 1.49037 / 58.2 |  |
| 7 | 464.659 | 1 | air | asphere |
| 8 | 99.844 | 34.55 | 1.58913 / 61.3 |  |
| 9 | -184.492 | 19.63 | air |  |
| 10 | 255.391 | 10 | 1.48928 / 58.5 |  |
| 11 | 1010.03 | 37.58 | air | asphere |
| 12 | -49.762 | 5 | 1.48874 / 58.2 | asphere |
| 13 | -60 | 15 | 1.43660 / 63.8 | cooling liquid |
| 14 | infinity | 10.3 | 1.55206 / 57.0 | glass of the tube |
| 15 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9635E-07 | -1.2315E-11 | 3.2163E-15 | -6.2724E-21 |
| 3 | 0 | -5.3202E-07 | -1.0469E-11 | -3.7458E-14 | 3.694E-18 |
| 7 | 0 | -7.2188E-08 | -5.4865E-11 | 7.5315E-15 | -2.1447E-19 |
| 11 | 0 | 2.5169E-07 | -3.1203E-10 | 2.1362E-13 | -5.5256E-17 |
| 12 | 0 | -1.041E-06 | 7.3614E-10 | -2.6902E-13 | 8.3176E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 10.3 | mm | 0.1 | printed | last distance of the table |
| magnification | magnification | paraxial | -0.05 |  | 0.001 | printed | conditions for all embodiments: 20 times |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4: the patent prints the radius 771.64. With it the image is 70 mm off and the picture has
  half the size. With 77.164 the image lies at the printed place and the magnification is 0.050 as
  in the other embodiments, so the decimal point has moved by one place. So 77.164 is used here.
- Focal length: not printed. The table gives 134.9 mm.
- The tube face at the end of the table is curved with a radius of -350 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Magnification, F-number and field: the text gives them for all embodiments together: 20 times,
  F/1.03 or less, a screen of 254 cm in diagonal.
