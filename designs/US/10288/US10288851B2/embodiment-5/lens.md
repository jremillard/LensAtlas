# Infrared lens, 4 elements, 1.651 mm, f/1.5

- lens: US10288851B2/embodiment-5
- source: US10288851B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.651
- f_number: 1.5
- half_field_deg: 43.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.651 mm at f/1.5, with a
half field of 43.5 degrees.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.088 | air |  |
| 2 | infinity | -0.088 | air | stop |
| 3 | 1.296 | 0.415 | 1.5275 / 56.000 | asphere |
| 4 | 8.276 | 0.303 | air | asphere |
| 5 | -1.911 | 0.531 | 1.6157 / 23.970 | asphere |
| 6 | -0.714 | 0.034 | air | asphere |
| 7 | -0.773 | 0.388 | 1.5275 / 56.000 | asphere |
| 8 | -0.786 | 0.031 | air | asphere |
| 9 | 0.913 | 0.301 | 1.5275 / 56.000 | asphere |
| 10 | 0.496 | 0.716 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.49794 | 3.7382E-01 | -6.1104E+00 | 4.3667E+01 | -1.6044E+02 | 2.8976E+02 | -2.0498E+02 |
| 4 | 45.837 | 9.3176E-02 | -1.6832E+00 | 8.4702E+00 | -2.0927E+01 | 2.6672E+01 | -1.3993E+01 |
| 5 | 4.0891 | -2.6968E-01 | -3.7222E+00 | 2.099E+01 | -5.5783E+01 | 7.6743E+01 | -3.9035E+01 |
| 6 | -0.79266 | -3.4358E-01 | 1.3373E+00 | -2.7419E+00 | 9.887E+00 | -2.0163E+01 | 1.357E+01 |
| 7 | -0.35274 | 4.1874E-01 | -1.2544E-01 | 5.201E+00 | -1.3963E+01 | 1.4766E+01 | -5.8032E+00 |
| 8 | -1.6196 | 4.1944E-01 | -1.552E+00 | 2.5617E+00 | -2.4637E+00 | 1.9134E+00 | -7.2651E-01 |
| 9 | -15.59 | -1.1231E-01 | -1.0772E+00 | 1.8161E+00 | -1.1938E+00 | 3.7337E-01 | -4.6883E-02 |
| 10 | -3.9414 | -2.4454E-01 | -8.3701E-03 | 1.8965E-01 | -2.1312E-01 | 9.7222E-02 | -1.5721E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.651 | mm | 0.00991 | printed | lens table in text.md |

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
