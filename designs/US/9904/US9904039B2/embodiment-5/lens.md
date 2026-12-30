# Near-infrared lens, 4 elements, 5.098 mm, f/2.2

- lens: US9904039B2/embodiment-5
- source: US9904039B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.098
- f_number: 2.2
- half_field_deg: 23.5
- wavelength_um: 0.85
- reading: AI

## Description

A near-infrared lens by Sintai Optical and Asia Optical from the patent "Near infrared lens
assembly". It has 4 elements with 8 aspheric surfaces. The focal length is 5.098 mm at f/2.2, with a
half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is the usual one of this glass or plastic at 0.85 µm, estimated from the printed
  index at the d line and the Abbe number. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.43554 | 0.419 | 1.5267 / 56.1 | asphere |
| 2 | 3.95324 | 0.151 | air | asphere |
| 3 | 2.48878 | 0.748 | 1.5267 / 56.1 | asphere |
| 4 | 13.67312 | 0.109 | air | asphere |
| 5 | infinity | 1.295 | air | stop |
| 6 | -5.07932 | 0.685 | 1.6178 / 23.9 | asphere |
| 7 | -9.10989 | 0.343 | air | asphere |
| 8 | -10 | 0.751 | 1.5267 / 56.1 | asphere |
| 9 | 4.37167 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.5098 / 64.2 | plane plate |
| 11 | infinity | 0.589 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.27813 | -1.90187E-03 | -4.92307E-03 | 6.61652E-04 | 3.86792E-04 | -3.62263E-05 |
| 2 | 0 | 2.76139E-03 | 2.05882E-03 | -8.01541E-04 | -1.49895E-05 | 2.3776E-04 |
| 3 | 1.99587 | 1.8241E-02 | 3.0367E-03 | -1.21116E-03 | -1.78317E-03 | 3.17281E-04 |
| 4 | 0 | 5.51339E-03 | 1.92924E-03 | -1.14931E-03 | -4.00069E-05 | 1.15572E-03 |
| 6 | 20.5658 | -5.17541E-02 | -4.76376E-02 | -2.07237E-02 | 4.54269E-02 | -4.04253E-02 |
| 7 | -197.42 | -5.34501E-02 | -2.44996E-02 | 8.71643E-03 | -7.17447E-04 | -2.99506E-04 |
| 8 | 0 | -8.11005E-02 | -1.83385E-02 | 5.8868E-03 | 3.3372E-03 | -1.19705E-03 |
| 9 | 0 | -7.29852E-02 | 5.69264E-03 | -3.14163E-04 | 2.44243E-05 | -1.40234E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.098 | mm | 0.02039 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent shows its diagrams for 0.80, 0.85 and 0.90 µm. The table prints indices at the d line,
  and with them the focal length comes out about 2 % too short. The lens is written with the usual
  indices of these materials at 0.85 µm: 1.5267 in place of 1.535, 1.6178 in place of 1.636, 1.5098
  in place of 1.517. With these the printed focal length is met.
- The patent prints a field of view of 94 degrees. A field of 23.5 degrees to each side is used
  here: beyond about 25 degrees the rays miss the later surfaces, and up to there the image is
  sharp. The printed number is probably twice the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
