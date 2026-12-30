# Zoom lens, 5 elements, 0.653 mm

- lens: US11808928B2/embodiment-5
- source: US11808928B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Combined zoom dual-camera lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 0.653 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3988 | 0.24 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.294 | 0.7569 | air | asphere |
| 3 | 1.8212 | 0.7934 | 1.67 / 20.4 | element 2, asphere |
| 4 | -4.9885 | 0.2702 | air | asphere |
| 5 | -2.7908 | 0.2627 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.9609 | 0.1 | air | asphere |
| 7 | 1.3141 | 0.2407 | 1.67 / 20.4 | element 4, asphere |
| 8 | 1.2299 | 0.1588 | air | asphere |
| 9 | 2.8197 | 0.5526 | 1.54 / 55.9 | element 5, asphere |
| 10 | -0.7253 | 0.2887 | air | asphere |
| 11 | infinity | 0.2121 | 1.52 / 64.2 |  |
| 12 | infinity | 0.6226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9088 | 6.5119E-01 | -6.6737E-01 | 4.954E-01 | -2.6323E-01 | 9.7613E-02 | -2.4518E-02 | 3.9658E-03 |
| 2 | 0.0652 | 3.7792E-01 | -1.0715E+00 | 1.0595E+01 | -4.0376E+01 | 8.3612E+01 | -1.0325E+02 | 7.4636E+01 |
| 3 | 0.2043 | -3.4732E-01 | 9.5981E-01 | -2.3267E+00 | 1.5388E+00 | 6.0047E+00 | -1.9583E+01 | 2.5218E+01 |
| 4 | 3.198 | -2.8703E-01 | 1.2621E+00 | -5.6391E+00 | 1.733E+01 | -3.4437E+01 | 4.2572E+01 | -2.9773E+01 |
| 5 | 22.1647 | -2.8377E-01 | -1.098E+00 | 8.5469E+01 | -1.0283E+03 | 7.2889E+03 | -3.3342E+04 | 9.6915E+04 |
| 6 | 43.1719 | -1.9037E+00 | 1.2426E+01 | 2.6323E+02 | -8.7147E+03 | 1.3743E+05 | -1.3174E+06 | 7.6485E+06 |
| 7 | -22.5293 | -2.0625E+00 | 4.7769E+01 | -1.6653E+03 | 4.1939E+04 | -6.7108E+05 | 6.7375E+06 | -4.117E+07 |
| 8 | -0.7248 | -1.9212E+00 | 1.1805E+01 | -7.7689E+01 | 3.4286E+02 | 8.0076E+02 | -2.2161E+04 | 1.268E+05 |
| 9 | 11.7497 | -9.8031E-01 | 8.3824E+00 | -6.4655E+01 | 4.1916E+02 | -1.7688E+03 | 4.6801E+03 | -7.5806E+03 |
| 10 | -0.1409 | 3.3109E-01 | 4.6224E-03 | 8.5742E+00 | -6.0407E+01 | 3.1029E+02 | -1.0382E+03 | 2.2774E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.7181E-04 | 1.5307E-05 |
| 2 | -2.9003E+01 | 4.6731E+00 |
| 3 | -1.5351E+01 | 3.6366E+00 |
| 4 | 9.0726E+00 | -1.1113E-01 |
| 5 | -1.6321E+05 | 1.2237E+05 |
| 6 | -2.4591E+07 | 3.3618E+07 |
| 7 | 1.3993E+08 | -2.0276E+08 |
| 8 | -3.2183E+05 | 3.139E+05 |
| 9 | 6.902E+03 | -2.712E+03 |
| 10 | -2.8331E+03 | 1.4724E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.6226 | mm | 0.013 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 0.6532 mm follows from the table.
