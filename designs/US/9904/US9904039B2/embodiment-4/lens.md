# Near-infrared lens, 4 elements, 5.13 mm, f/2.2

- lens: US9904039B2/embodiment-4
- source: US9904039B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.13
- f_number: 2.2
- half_field_deg: 23
- wavelength_um: 0.85
- reading: AI

## Description

A near-infrared lens by Sintai Optical and Asia Optical from the patent "Near infrared lens
assembly". It has 4 elements with 8 aspheric surfaces. The focal length is 5.13 mm at f/2.2, with a
half field of 23 degrees.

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
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.39987 | 0.837 | 1.5357 / 56.1 | asphere |
| 2 | -9.80467 | 0.15 | air | asphere |
| 3 | 9.74834 | 0.35 | 1.5662 / 30.2 | asphere |
| 4 | 5.45457 | 0.232 | air | asphere |
| 5 | infinity | 1.234 | air | stop |
| 6 | -6.30719 | 1.001 | 1.5357 / 56.1 | asphere |
| 7 | -4.52671 | 0.397 | air | asphere |
| 8 | -1.82312 | 0.35 | 1.5357 / 56.1 | asphere |
| 9 | -7 | 0.15 | air | asphere |
| 10 | infinity | 0.21 | 1.5098 / 64.2 | plane plate |
| 11 | infinity | 0.49 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.26199 | 8.50175E-04 | -5.83519E-03 | -3.36563E-04 | 2.9388E-04 | 1.16937E-04 |
| 2 | 0 | 3.70027E-03 | 2.21037E-03 | -6.82355E-04 | -1.65613E-04 | 2.79955E-04 |
| 3 | 35.7167 | 2.7925E-02 | 6.75121E-03 | -2.09445E-03 | -2.79056E-03 | -3.35083E-04 |
| 4 | 0 | -3.89688E-04 | -4.59775E-03 | -6.36367E-03 | -4.72231E-03 | 1.61195E-03 |
| 6 | 30.2622 | -6.681E-02 | -1.35773E-02 | -5.00447E-02 | 5.40836E-02 | -4.49342E-02 |
| 7 | -1.64817 | 5.8376E-03 | -1.03933E-02 | -1.6329E-04 | -2.85465E-03 | 1.09718E-03 |
| 8 | 0 | 8.07492E-02 | -2.00013E-02 | -1.72325E-03 | 1.12861E-03 | 3.12231E-04 |
| 9 | 0 | 1.4446E-02 | -1.78127E-02 | 1.02944E-03 | 6.85015E-04 | -1.11849E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.02052 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent shows its diagrams for 0.80, 0.85 and 0.90 µm. The table prints indices at the d line,
  and with them the focal length comes out about 2 % too short. The lens is written with the usual
  indices of these materials at 0.85 µm: 1.5357 in place of 1.544, 1.5662 in place of 1.582, 1.5098
  in place of 1.517. With these the printed focal length is met.
- The patent prints a field of view of 92 degrees. A field of 23 degrees to each side is used here:
  beyond about 25 degrees the rays miss the later surfaces, and up to there the image is sharp. The
  printed number is probably twice the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
