# Projection lens with an image inside, 17 elements, 1 mm, f/2.41

- lens: US10871638B2/example-3
- source: US10871638B2
- example: Example 3, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.41
- half_field_deg: 68.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 17 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/2.41, with a half field of 68.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 201 from surface 1.
- Stop: 1.51 behind surface 26, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1529 | 0.6704 | 1.53158 / 55.08 | asphere |
| 2 | 202.6841 | 1.9082 | air | asphere |
| 3 | 12.1688 | 0.4125 | 1.58913 / 61.13 |  |
| 4 | 4.1181 | 0.8886 | air |  |
| 5 | 7.6004 | 0.289 | 1.8919 / 37.13 |  |
| 6 | 3.1818 | 0.6434 | air |  |
| 7 | 5.448 | 0.2309 | 1.71299 / 53.87 |  |
| 8 | 2.6068 | 1.1065 | air |  |
| 9 | 3.5711 | 0.4393 | 1.58573 / 59.70 | asphere |
| 10 | 3.3074 | 1.3408 | air | asphere |
| 11 | infinity | 3.486 | 1.56883 / 56.04 | plane plate |
| 12 | infinity | 0.2682 | air |  |
| 13 | 6.7031 | 1.8088 | 1.7725 / 49.60 |  |
| 14 | -5.072 | 0.2682 | 1.7552 / 27.51 |  |
| 15 | -10.8641 | 2.111 | air |  |
| 16 | 6.5098 | 1.8446 | 1.497 / 81.54 |  |
| 17 | -3.2822 | 0.2384 | 1.84666 / 23.78 |  |
| 18 | -8.7186 | 3.023 | air |  |
| 19 | -5.0235 | 0.5702 | 1.6935 / 53.18 | asphere |
| 20 | -2.9243 | 8.8304 | air | asphere |
| 21 | -16.4234 | 1.3992 | 1.7725 / 49.60 |  |
| 22 | -7.8528 | 13.6196 | air |  |
| 23 | 141.8523 | 0.9549 | 1.8061 / 33.27 |  |
| 24 | -23.9609 | 13.6374 | air |  |
| 25 | 3.7454 | 0.4792 | 1.51742 / 52.43 |  |
| 26 | 4.7184 | 5.6704 | air |  |
| 27 | -3.4646 | 0.2025 | 1.85478 / 24.80 |  |
| 28 | 13.3888 | 0.0205 | air |  |
| 29 | 14.837 | 1.0369 | 1.497 / 81.54 |  |
| 30 | -4.7243 | 0.0054 | air |  |
| 31 | 20.1826 | 1.4799 | 1.497 / 81.54 |  |
| 32 | -7.1576 | 3.8801 | air |  |
| 33 | 19.1501 | 0.9792 | 1.89286 / 20.36 |  |
| 34 | -25.5787 | 3.0838 | air |  |
| 35 | infinity | 11.7989 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -12.7295674 | 1.42973136E-02 | -3.48133676E-04 | -6.81716848E-04 | 2.14592422E-04 | -1.59249717E-05 | -5.0276077E-06 | 9.77912533E-07 | 3.34914085E-08 | -1.92985707E-08 | 5.42960143E-10 | 1.7267863E-10 | -9.88585483E-12 | -5.96322667E-13 | 4.46673717E-14 |
| 2 | -1.000000074 | 3.47410432E-02 | -3.80851717E-02 | 4.58510213E-02 | -3.838609E-02 | 2.22255272E-02 | -9.12498681E-03 | 2.71211505E-03 | -5.90895995E-04 | 9.44996338E-05 | -1.09656157E-05 | 8.9771574E-07 | -4.91123449E-08 | 1.60995958E-09 | -2.38994418E-11 |
| 9 | 0 | 0 | -2.0810664E-02 | 0 | 2.3576631E-04 | 0 | 3.8640385E-04 | 0 | -2.95361976E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -1.80527659E-02 | 0 | -2.66597117E-05 | 0 | 5.55469832E-04 | 0 | -6.28445237E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -15.9483756 | -2.91220559E-02 | 7.0764807E-02 | -6.04411405E-02 | 2.31051346E-03 | 3.35055933E-02 | -1.871918E-02 | -3.68058266E-03 | 6.08298549E-03 | -9.73321451E-04 | -6.60937158E-04 | 2.35493607E-04 | 1.01171525E-05 | -1.36041129E-05 | 1.52978361E-06 |
| 20 | -3.77603303 | -3.45925783E-02 | 7.89817388E-02 | -5.42642498E-02 | -9.98905041E-04 | 2.45535392E-02 | -9.22986563E-03 | -3.81079068E-03 | 2.63722174E-03 | 1.94537355E-04 | -3.48179138E-04 | 2.17923204E-05 | 1.9043883E-05 | -2.23448605E-06 | -1.89943764E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
