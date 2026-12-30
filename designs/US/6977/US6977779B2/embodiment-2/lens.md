# Phone camera lens of three plastic lenses, 3.7 mm, f/2.4, embodiment 2

- lens: US6977779B2/embodiment-2
- source: US6977779B2
- example: Embodiment 2 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.4
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 3.7 mm at f/2.4, with a half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1261 | air | stop |
| 2 | 2.8643 | 1.1161 | 1.5311 / 55.5 | element 1, asphere |
| 3 | -2.3739 | 0.6184 | air | asphere |
| 4 | -0.6599 | 0.6822 | 1.5836 / 30.2 | element 2, asphere |
| 5 | -1.1365 | 0.1136 | air | asphere |
| 6 | 1.7287 | 0.8598 | 1.5311 / 55.5 | element 3, asphere |
| 7 | 1.9151 | 1.1529 | air | asphere |
| 8 | infinity | 0.4 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.3393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.02 | -4.9246E-02 | 1.1392E-01 | -1.1337E-01 | -1.6626E-01 | 3.8702E-02 | 2.5209E-01 | 7.0395E-03 | -2.2697E-01 |
| 3 | 0.1846 | 2.5741E-02 | -8.8401E-02 | -1.76E-02 | -4.8302E-02 | 3.7208E-03 | 6.945E-02 | 2.9505E-03 | -4.3145E-02 |
| 4 | -0.945453 | 2.2887E-01 | -1.3251E-02 | -1.2624E-01 | 3.1404E-01 | 1.561E-03 | -1.7394E-01 | 6.7735E-03 | 4.017E-02 |
| 5 | -6.2765 | -3.4282E-02 | -1.4959E-01 | 5.0785E-02 | 1.6916E-01 | -7.4048E-03 | -5.1967E-02 | 4.7591E-04 | 5.103E-03 |
| 6 | -0.7168 | -8.7033E-02 | -5.8109E-03 | -5.242E-02 | 2.6423E-02 | 1.7786E-02 | -5.2699E-03 | -7.5829E-03 | 2.5964E-03 |
| 7 | -0.85823 | -4.6906E-02 | -1.3795E-01 | 6.1816E-02 | 2.2317E-02 | -1.4424E-02 | -5.5949E-03 | 4.2663E-03 | -7.3668E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.0148 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.3393 | mm | 0.04 | printed | Embodiment 2 in text.md |
| ratio | focal length of the lens divided by that of the first element |  | 1.42 |  | 0.006 | printed | the table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.7492). The
  printed focal length is rounded.
- **Doubtful values:** a ray tracer gives another value than this: `f` (calculated 3.749). The
  printed 3.7 is shortened: with 3.75 the printed ratio f/f1 = 1.42 follows, with 3.7 it would be
  1.40.
- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The aspheric terms have odd powers too.
- The cover plate is printed without an Abbe number; 64.2 (BK7) is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
