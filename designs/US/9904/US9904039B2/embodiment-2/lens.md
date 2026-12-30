# Near-infrared lens, 4 elements, 5.083 mm, f/2.2

- lens: US9904039B2/embodiment-2
- source: US9904039B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.083
- f_number: 2.2
- half_field_deg: 23.5
- wavelength_um: 0.85
- reading: AI

## Description

A near-infrared lens by Sintai Optical and Asia Optical from the patent "Near infrared lens
assembly". It has 4 elements with 8 aspheric surfaces. The focal length is 5.083 mm at f/2.2, with a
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
| 1 | 2.53234 | 0.46 | 1.5267 / 56.1 | asphere |
| 2 | 4.16824 | 0.15 | air | asphere |
| 3 | 2.39625 | 0.68 | 1.5267 / 56.1 | asphere |
| 4 | 7 | 0.153 | air | asphere |
| 5 | infinity | 1.32 | air | stop |
| 6 | -5.67375 | 0.559 | 1.6178 / 23.9 | asphere |
| 7 | -3.4522 | 0.699 | air | asphere |
| 8 | -1.63948 | 0.528 | 1.5267 / 56.1 | asphere |
| 9 | -7 | 0.15 | air | asphere |
| 10 | infinity | 0.21 | 1.5098 / 64.2 | plane plate |
| 11 | infinity | 0.49 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.4976 | -2.45659E-04 | -3.14267E-03 | 8.31292E-04 | 4.52105E-04 | 2.9143E-05 |
| 2 | 0 | 1.20352E-03 | 1.94359E-03 | -9.32779E-05 | 3.49476E-04 | 4.76111E-04 |
| 3 | 2.04636 | 1.69894E-02 | 2.33948E-03 | -2.04039E-03 | -1.71241E-03 | 1.09559E-03 |
| 4 | 0 | 1.73167E-02 | 5.05259E-03 | -2.31223E-03 | -5.65035E-04 | 4.17727E-03 |
| 6 | 23.7031 | -4.34663E-02 | -2.31927E-02 | -2.72808E-02 | 2.19635E-02 | -1.86886E-02 |
| 7 | -1.10801 | -1.19873E-02 | -1.97693E-02 | -2.15195E-03 | -3.61622E-03 | 2.28346E-03 |
| 8 | 0 | 4.93839E-02 | -1.09203E-02 | -9.06458E-03 | 3.2413E-03 | 1.03739E-03 |
| 9 | 0 | 1.18861E-02 | -1.77139E-02 | 1.93381E-03 | 1.24811E-04 | -2.69907E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.083 | mm | 0.02033 | printed | lens table in text.md |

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
