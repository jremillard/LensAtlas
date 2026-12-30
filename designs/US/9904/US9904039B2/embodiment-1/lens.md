# Near-infrared lens, 4 elements, 5.093 mm, f/2.2

- lens: US9904039B2/embodiment-1
- source: US9904039B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.093
- f_number: 2.2
- half_field_deg: 23.5
- wavelength_um: 0.85
- reading: AI

## Description

A near-infrared lens by Sintai Optical and Asia Optical from the patent "Near infrared lens
assembly". It has 4 elements with 8 aspheric surfaces. The focal length is 5.093 mm at f/2.2, with a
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
| 1 | 2.30411 | 0.447 | 1.5267 / 56.1 | asphere |
| 2 | 3.58473 | 0.093 | air | asphere |
| 3 | 2.45814 | 0.784 | 1.5808 / 61.2 | asphere |
| 4 | 6.84903 | 0.18 | air | asphere |
| 5 | infinity | 1.317 | air | stop |
| 6 | -4.94095 | 0.972 | 1.6178 / 23.9 | asphere |
| 7 | -3.80651 | 0.424 | air | asphere |
| 8 | -1.76386 | 0.333 | 1.5267 / 56.1 | asphere |
| 9 | -7 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.5098 / 64.2 | plane plate |
| 11 | infinity | 0.54 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.99783 | 5.61679E-04 | -4.46319E-03 | 7.09092E-04 | 5.14565E-04 | -3.13089E-06 |
| 2 | 0 | 2.51396E-03 | 2.63154E-03 | -2.3023E-04 | 1.07719E-04 | 4.45165E-04 |
| 3 | 2.06045 | 1.49677E-02 | 4.50403E-03 | -1.2028E-03 | -1.64943E-03 | 8.5225E-04 |
| 4 | 0 | 1.55519E-02 | 6.00661E-03 | -2.88119E-04 | -8.93666E-04 | 4.43272E-03 |
| 6 | 18.1205 | -5.44221E-02 | -1.22054E-02 | -4.25276E-02 | 4.54063E-02 | -3.43335E-02 |
| 7 | -2.6389 | -5.8536E-03 | -1.3512E-02 | 3.38004E-04 | -2.28701E-03 | 7.44277E-04 |
| 8 | 0 | 7.4966E-02 | -2.1762E-02 | -1.95723E-03 | 1.03275E-03 | 4.16999E-04 |
| 9 | 0 | 1.56278E-02 | -1.73922E-02 | 7.07543E-04 | 8.37928E-04 | -1.36094E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.093 | mm | 0.02037 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent shows its diagrams for 0.80, 0.85 and 0.90 µm. The table prints indices at the d line,
  and with them the focal length comes out about 2 % too short. The lens is written with the usual
  indices of these materials at 0.85 µm: 1.5267 in place of 1.535, 1.5808 in place of 1.589, 1.6178
  in place of 1.636, 1.5098 in place of 1.517. With these the printed focal length is met.
- The patent prints a field of view of 94 degrees. A field of 23.5 degrees to each side is used
  here: beyond about 25 degrees the rays miss the later surfaces, and up to there the image is
  sharp. The printed number is probably twice the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
