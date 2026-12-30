# Projection lens with plastic aspheres, 53 degrees

- lens: US7310188B2/example-3
- source: US7310188B2
- example: Example 3, table 3 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a front projector, telecentric toward the display. Two of its lenses are plastic
with aspheric faces. By Fujinon Corporation, from the patent "Projection lens and projection type
display device using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths for a focal length of 1. They count as mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 0.4 mm
  for drawings.
- Half field: 26.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.5273 | 0.0691 | 1.49601 / 55.8 | element 1 |
| 2 | 1.2465 | 0.1322 | air |  |
| 3 | 2.2861 | 0.1234 | 1.51007 / 56.2 | element 2, asphere |
| 4 | 0.965 | 1.0892 | air | asphere |
| 5 | 2.7715 | 0.2634 | 1.8 / 48 | element 3 |
| 6 | -3.6643 | 0.5427 | air |  |
| 7 | infinity | 1.4664 | air | mask |
| 8 | -0.9148 | 0.0449 | 1.7496 / 27.5 | element 4 |
| 9 | 3.4055 | 0.2473 | 1.76264 / 51.7 | cemented, element 5 |
| 10 | -1.2415 | 0.2913 | air |  |
| 11 | 4.6813 | 0.3386 | 1.51007 / 56.2 | element 6, asphere |
| 12 | -3.5887 | 0.0099 | air | asphere |
| 13 | 1.8875 | 0.3786 | 1.63001 / 60 | element 7 |
| 14 | -18.925 | 0.5797 | air |  |
| 15 | infinity | 1.2087 | 1.51633 / 64.1 |  |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.0671E-01 | -3.4241E-02 | -7.4917E-02 | 8.0334E-02 |
| 4 | 0 | 2.3882E-03 | -1.3119E-01 | -1.6157E-01 | 2.5907E-02 |
| 11 | -0.0008 | 1.6541E-01 | 1.1115E-01 | 2.1478E-01 | -3.7395E-02 |
| 12 | 0.0065 | 1.7754E-01 | 1.8319E-01 | 2.0472E-02 | 4.5283E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Example 3, table 3 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.012 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- The focus for a far object lies 0.0089 in front of the last surface. For a screen about 113 focal
  lengths away it lies on it, so the lens was calculated for a screen at such a distance.
- With a stop at surface 9 and a pupil of 0.32, beams over the whole field meet within 0.00561
  (rms).
- A mask (light stop) stands at surface 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
