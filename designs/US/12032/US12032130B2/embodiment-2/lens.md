# Wide-angle lens, 6 elements, 3.251 mm, f/2.4

- lens: US12032130B2/embodiment-2
- source: US12032130B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.251
- f_number: 2.4
- half_field_deg: 61.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.251 mm at f/2.4, with a half field of 61.19
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.161 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 1.875 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.875 | air | printed place of the stop |
| 2 | -5.647 | 0.359 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | -30.655 | 1.021 | air | 2 in the patent, asphere |
| 4 | 2.849 | 0.334 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 7.182 | 0.275 | air | 4 in the patent, asphere |
| 6 | -61.41 | 0.762 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.396 | 0.02 | air | 6 in the patent, asphere |
| 8 | 17.841 | 0.255 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 2.233 | 0.539 | air | 8 in the patent, asphere |
| 10 | -4.025 | 1.552 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.016 | 0.284 | air | 10 in the patent, asphere |
| 12 | 7.607 | 0.569 | 1.5876 / 29.04 | 11 in the patent, element 6, asphere |
| 13 | 1.026 | 0.607 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.21 | 13 in the patent |
| 15 | infinity | 0.577 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.172 | 1.1153E-01 | -5.8722E-02 | 3.3985E-02 | -1.5362E-02 | 4.9564E-03 | -1.0515E-03 | 1.3375E-04 |
| 3 | -66.257 | 1.5084E-01 | -6.6538E-02 | 3.8264E-02 | -1.7291E-03 | -1.8239E-02 | 1.657E-02 | -6.8856E-03 |
| 4 | -0.62105 | 1.6964E-02 | -1.4262E-01 | 6.2848E-01 | -1.9729E+00 | 3.6739E+00 | -4.2265E+00 | 2.9015E+00 |
| 5 | -42.836 | 1.1588E-02 | -1.1397E-01 | 5.6465E-01 | -2.4623E+00 | 6.2754E+00 | -9.7374E+00 | 9.0147E+00 |
| 6 | -80 | -3.3293E-02 | -6.3635E-02 | -7.2675E-02 | 5.5863E-01 | -2.299E+00 | 4.8036E+00 | -5.5953E+00 |
| 7 | -2.2683 | 5.8998E-02 | -5.2771E-01 | 1.5435E+00 | -4.2246E+00 | 8.3826E+00 | -1.1094E+01 | 9.1637E+00 |
| 8 | -29.671 | -1.5909E-01 | 1.593E-01 | -5.1604E-01 | 1.0695E+00 | -1.531E+00 | 1.4927E+00 | -9.247E-01 |
| 9 | -26.713 | -1.1811E-02 | -2.0167E-02 | 1.0959E-02 | -6.0687E-04 | 8.5886E-04 | -1.9329E-03 | 1.0657E-03 |
| 10 | -3.9624 | -4.0134E-02 | 3.7083E-02 | -5.1562E-02 | 7.2059E-02 | -5.7455E-02 | 2.5647E-02 | -6.423E-03 |
| 11 | -1.455 | 1.1119E-01 | -1.6305E-01 | 1.4104E-01 | -8.7063E-02 | 3.7061E-02 | -1.0305E-02 | 1.7805E-03 |
| 12 | -6.2389 | -5.8613E-02 | 8.9785E-03 | 9.6903E-04 | -7.2204E-04 | 1.5837E-04 | -1.913E-05 | 1.3458E-06 |
| 13 | -4.457 | -3.6611E-02 | 9.9315E-03 | -1.9938E-03 | 2.803E-04 | -2.679E-05 | 1.6486E-06 | -6.1261E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.9013E-06 | 2.1951E-07 |
| 3 | 1.3931E-03 | -1.1173E-04 |
| 4 | -1.0748E+00 | 1.6418E-01 |
| 5 | -4.5142E+00 | 9.3359E-01 |
| 6 | 3.1229E+00 | -5.3718E-01 |
| 7 | -4.2754E+00 | 8.5621E-01 |
| 8 | 3.2302E-01 | -4.8161E-02 |
| 9 | -2.4596E-04 | 2.0892E-05 |
| 10 | 8.4575E-04 | -4.5667E-05 |
| 11 | -1.7395E-04 | 7.3604E-06 |
| 12 | -5.1681E-08 | 8.3924E-10 |
| 13 | 1.2407E-09 | -1.0474E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.251 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.19 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.161 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 1.875 leads there. At half to two thirds of the field the
  light spot is now 1.7 micrometers (rms radius); before, it was 40.
