# Infrared lens, 4 elements, 4.403 mm, f/2.4

- lens: US10228542B2/embodiment-5
- source: US10228542B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.403
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 4.403 mm at f/2.4, with a
half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3500 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.595 | 0.89 | 1.5364 / 56.000 | asphere |
| 3 | 3.355 | 0.121 | air | asphere |
| 4 | infinity | 0.156 | air | stop |
| 5 | 5.024 | 0.365 | 1.6291 / 21.500 | asphere |
| 6 | 5.206 | 0.47 | air | asphere |
| 7 | -9.806 | 1.467 | 1.6162 / 23.970 | asphere |
| 8 | -1.6 | 0.468 | air | asphere |
| 9 | -1.667 | 0.445 | 1.6291 / 21.500 | asphere |
| 10 | 6.097 | 0.544 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.075 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.034283 | 1.1032E-04 | 4.7704E-03 | -2.9726E-03 | 2.9195E-03 | 2.6712E-05 |
| 3 | -8.7586 | 1.8469E-02 | -1.0791E-02 | -8.6025E-03 | 2.348E-02 | -2.2376E-02 |
| 5 | -58.159 | -2.5303E-02 | -6.3546E-02 | -1.8315E-02 | 6.539E-02 | -4.2075E-02 |
| 6 | -19.89 | -2.9337E-02 | -1.7596E-02 | 3.4571E-03 | 6.271E-03 | 1.1995E-02 |
| 7 | -36.186 | -3.8366E-02 | 5.1598E-03 | -1.2022E-02 | -4.0816E-04 | 1.9043E-03 |
| 8 | -0.91698 | 6.8827E-02 | -2.41E-02 | 1.0584E-02 | -2.0709E-03 | 9.4568E-05 |
| 9 | -5.5972 | -1.5878E-02 | 8.691E-03 | -2.6359E-04 | -2.0253E-04 | 1.7584E-05 |
| 10 | 3.7657 | -3.9438E-02 | 9.4188E-03 | -1.9771E-03 | 2.2033E-04 | -1.0637E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.403 | mm | 0.02642 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.544, 1.636, 1.651), but the printed focal lengths of the
  single lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5364 in
  place of 1.544, 1.6162 in place of 1.636, 1.6291 in place of 1.651. The plastics with these
  numbers have about such indices near 0.94 µm. The lens is written with these calculated indices;
  the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
