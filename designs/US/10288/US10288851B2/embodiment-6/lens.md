# Infrared lens, 4 elements, 1.703 mm, f/1.6

- lens: US10288851B2/embodiment-6
- source: US10288851B2
- example: Embodiment 6, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.703
- f_number: 1.6
- half_field_deg: 42.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.703 mm at f/1.6, with a
half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.057 | air |  |
| 2 | infinity | -0.057 | air | stop |
| 3 | 1.266 | 0.427 | 1.5275 / 56.000 | asphere |
| 4 | 15.632 | 0.327 | air | asphere |
| 5 | -1.629 | 0.566 | 1.6157 / 23.970 | asphere |
| 6 | -0.668 | 0.034 | air | asphere |
| 7 | -0.718 | 0.301 | 1.5275 / 56.000 | asphere |
| 8 | -0.807 | 0.031 | air | asphere |
| 9 | 0.957 | 0.309 | 1.5275 / 56.000 | asphere |
| 10 | 0.508 | 0.716 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.33932 | 4.2183E-02 | -1.3901E+00 | 1.1976E+01 | -5.3184E+01 | 1.1057E+02 | -8.4274E+01 |
| 4 | -8.5789 | 3.6443E-01 | -5.7797E+00 | 3.867E+01 | -1.339E+02 | 2.2636E+02 | -1.429E+02 |
| 5 | 2.9736 | 1.2379E-01 | -9.6165E+00 | 5.7323E+01 | -1.7668E+02 | 2.8868E+02 | -1.8332E+02 |
| 6 | -0.72507 | -2.2628E+00 | 1.4039E+01 | -3.9322E+01 | 5.9023E+01 | -4.4795E+01 | 1.4332E+01 |
| 7 | -0.37982 | -2.4769E+00 | 2.1453E+01 | -6.4453E+01 | 1.0167E+02 | -8.1991E+01 | 2.7275E+01 |
| 8 | -1.8921 | 7.0739E-01 | -2.8563E+00 | 7.0128E+00 | -1.166E+01 | 1.0747E+01 | -3.81E+00 |
| 9 | -7.8723 | 6.9304E-02 | -1.7039E+00 | 2.8451E+00 | -2.1233E+00 | 7.8763E-01 | -1.1709E-01 |
| 10 | -3.4386 | -2.7835E-01 | -3.2848E-02 | 1.661E-01 | -8.0593E-02 | -2.1614E-03 | 6.1709E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.703 | mm | 0.01022 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5275 in place
  of 1.535, 1.6157 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
