# Near-infrared lens, 4 elements, 5.15 mm, f/2.2

- lens: US9904039B2/embodiment-3
- source: US9904039B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.2
- half_field_deg: 23
- wavelength_um: 0.85
- reading: AI

## Description

A near-infrared lens by Sintai Optical and Asia Optical from the patent "Near infrared lens
assembly". It has 4 elements with 8 aspheric surfaces. The focal length is 5.15 mm at f/2.2, with a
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
| 1 | 2.25158 | 0.871 | 1.5267 / 56.1 | asphere |
| 2 | -10 | 0.052 | air | asphere |
| 3 | 8.98839 | 0.35 | 1.5808 / 61.2 | asphere |
| 4 | 4.89229 | 0.287 | air | asphere |
| 5 | infinity | 1.251 | air | stop |
| 6 | -4.88123 | 0.937 | 1.6178 / 23.9 | asphere |
| 7 | -3.69061 | 0.452 | air | asphere |
| 8 | -1.71036 | 0.35 | 1.5267 / 56.1 | asphere |
| 9 | -7 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.5098 / 64.2 | plane plate |
| 11 | infinity | 0.54 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.82274 | 1.44808E-03 | -6.93076E-03 | -6.55964E-04 | 2.96323E-04 | 9.52171E-05 |
| 2 | 0 | 4.27625E-03 | 9.07289E-04 | -8.87061E-04 | -1.31743E-04 | 1.7916E-04 |
| 3 | -4.40154 | 2.30637E-02 | 7.8311E-03 | -1.24926E-03 | -2.56011E-03 | -6.45226E-04 |
| 4 | 0 | -7.65724E-03 | -4.29061E-03 | -5.35958E-03 | -4.70532E-03 | 1.27995E-03 |
| 6 | 17.7727 | -6.60891E-02 | -1.48968E-03 | -6.24095E-02 | 6.35314E-02 | -4.56776E-02 |
| 7 | -0.234674 | -1.42162E-02 | -1.04984E-02 | 9.3253E-05 | -3.02484E-03 | 1.09974E-03 |
| 8 | 0 | 6.44145E-02 | -2.13558E-02 | -2.98052E-03 | 1.60975E-03 | 6.24402E-04 |
| 9 | 0 | 1.27414E-02 | -1.94175E-02 | 1.53522E-03 | 6.46555E-04 | -1.11163E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent shows its diagrams for 0.80, 0.85 and 0.90 µm. The table prints indices at the d line,
  and with them the focal length comes out about 2 % too short. The lens is written with the usual
  indices of these materials at 0.85 µm: 1.5267 in place of 1.535, 1.5808 in place of 1.589, 1.6178
  in place of 1.636, 1.5098 in place of 1.517. With these the printed focal length is met.
- The patent prints a field of view of 92 degrees. A field of 23 degrees to each side is used here:
  beyond about 25 degrees the rays miss the later surfaces, and up to there the image is sharp. The
  printed number is probably twice the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
