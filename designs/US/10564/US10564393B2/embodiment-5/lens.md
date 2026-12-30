# Infrared lens, 4 elements, 2.54 mm, f/1.96

- lens: US10564393B2/embodiment-5
- source: US10564393B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.54
- f_number: 1.96
- half_field_deg: 46.45
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.54 mm at f/1.96, with a
half field of 46.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.339 | 0.429 | 1.6127 / 24 | asphere |
| 3 | 20.778 | 0 | air | asphere |
| 4 | infinity | 0.525 | air | stop |
| 5 | -16.328 | 0.354 | 1.6127 / 24 | asphere |
| 6 | 13.611 | 0.252 | air | asphere |
| 7 | -1.969 | 0.626 | 1.6127 / 24 | asphere |
| 8 | -0.91 | 0.022 | air | asphere |
| 9 | 1.118 | 0.438 | 1.6127 / 24 | asphere |
| 10 | 0.683 | 0.694 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.4 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.246 | 5.9853E-02 | -2.3996E-02 | -5.8338E-01 | 1.8193E+00 | -2.7655E+00 | 1.5352E+00 |
| 3 | 110.99 | -8.6413E-02 | -9.9129E-02 | 7.325E-02 | -8.4609E-02 | -5.375E-01 | 9.3605E-01 |
| 5 | 6.1845 | -2.6998E-01 | -1.8062E-01 | 1.5446E-02 | 3.1075E-01 | -1.4404E+00 | 1.2956E+00 |
| 6 | 24.935 | -1.0465E-01 | -2.1756E-01 | 3.4141E-01 | -5.2346E-01 | 2.7999E-01 | -3.7109E-02 |
| 7 | -3.5504 | 3.1257E-01 | -8.6546E-01 | 1.5932E+00 | -1.795E+00 | 1.0428E+00 | -2.4336E-01 |
| 8 | -3.197 | -1.5837E-01 | 1.0246E-01 | -1.7069E-01 | 2.8826E-01 | -1.7547E-01 | 3.5853E-02 |
| 9 | -1.3252 | -3.3444E-01 | 1.8073E-01 | -6.211E-02 | 1.2504E-02 | -1.353E-03 | 6.2583E-05 |
| 10 | -3.3444 | -1.1831E-01 | 5.0238E-02 | -1.3888E-02 | 1.8671E-03 | -9.4703E-05 | -1.9488E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.01524 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.636), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6127 in place of
  1.636. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table prints two numbers for the space behind the stop, 0.416 in all embodiments and 0.525 mm.
  The second one is taken: with it the focal length and the image distance come out as printed in
  all embodiments, with the first one they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
