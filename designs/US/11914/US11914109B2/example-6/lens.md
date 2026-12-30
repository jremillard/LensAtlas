# Miniature camera lens, 6 elements, 6.02 mm, f/1.31

- lens: US11914109B2/example-6
- source: US11914109B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 1.31
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group
including six lenses of ++−+−−, ++−++−, ++−+−+ or −+−++− refractive powers". It has 6 elements and
12 aspheric surfaces. The focal length is 6.02 mm at f/1.31.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.1233 | air | 0 in the patent, stop |
| 2 | 2.7 | 0.9218 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.7652 | 0.0269 | air | 2 in the patent, asphere |
| 4 | 1.7805 | 1.1987 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | 13.0169 | 0.0781 | air | 4 in the patent, asphere |
| 6 | -9.0955 | 0.24 | 1.67 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 3.2049 | 0.2296 | air | 6 in the patent, asphere |
| 8 | 1.8386 | 0.267 | 1.67 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.3778 | 1.1576 | air | 8 in the patent, asphere |
| 10 | -126.314 | 0.5493 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -103.1972 | 0.3063 | air | 10 in the patent, asphere |
| 12 | 1.7899 | 0.3101 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1.5714 | 0.2784 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7249 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1252 | 2.294E-03 | -7.2186E-03 | 2.615E-02 | -5.5658E-02 | 7.3568E-02 | -6.4675E-02 | 3.9341E-02 |
| 3 | -0.4162 | -1.3415E-01 | 2.9153E-01 | -5.6773E-01 | 7.9773E-01 | -8.023E-01 | 5.8406E-01 | -3.1097E-01 |
| 4 | -0.9967 | -1.2274E-01 | 3.0482E-01 | -6.2428E-01 | 9.2401E-01 | -9.8425E-01 | 7.6362E-01 | -4.3682E-01 |
| 5 | -74.2506 | 1.8852E-02 | 6.6147E-02 | -3.2057E-01 | 9.7434E-01 | -2.0695E+00 | 2.8907E+00 | -2.6968E+00 |
| 6 | -5.0349 | 1.6507E-02 | 3.0724E-01 | -1.0284E+00 | 2.3846E+00 | -4.1046E+00 | 5.0782E+00 | -4.4669E+00 |
| 7 | 0.6089 | -9.7501E-02 | 3.3225E-01 | -9.8449E-02 | -2.7607E+00 | 1.2329E+01 | -3.0255E+01 | 4.9262E+01 |
| 8 | -0.0338 | -1.7702E-01 | 1.4502E-02 | 8.979E-01 | -5.3301E+00 | 1.8475E+01 | -4.3458E+01 | 7.236E+01 |
| 9 | 0.7299 | -5.9796E-02 | -2.0759E-01 | 1.7526E+00 | -8.9994E+00 | 3.1233E+01 | -7.6051E+01 | 1.3304E+02 |
| 10 | 94.4995 | -5.2774E-02 | 9.5478E-02 | -1.9416E-01 | 1.2081E-01 | 4.0627E-01 | -1.3248E+00 | 2.0117E+00 |
| 11 | -99 | -2.1257E-01 | 4.9145E-01 | -1.1728E+00 | 2.254E+00 | -3.3338E+00 | 3.7319E+00 | -3.1477E+00 |
| 12 | -13.3042 | -2.2728E-01 | 5.6575E-02 | 1.7048E-01 | -4.5423E-01 | 6.9463E-01 | -7.3778E-01 | 5.6088E-01 |
| 13 | -1 | -3.7179E-01 | 2.9665E-01 | -2.1002E-01 | 8.7283E-02 | 3.0028E-02 | -8.5576E-02 | 7.5104E-02 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | -1.6922E-02 | 5.1865E-03 | -1.1256E-03 | 1.6901E-04 | -1.6698E-05 | 9.7643E-07 | -2.5601E-08 |
| 3 | 1.2171E-01 | -3.4932E-02 | 7.2571E-03 | -1.0614E-03 | 1.0359E-04 | -6.0546E-06 | 1.6023E-07 |
| 4 | 1.8567E-01 | -5.8639E-02 | 1.3615E-02 | -2.2643E-03 | 2.5599E-04 | -1.7661E-05 | 5.6201E-07 |
| 5 | 1.7291E+00 | -7.7528E-01 | 2.4341E-01 | -5.255E-02 | 7.4428E-03 | -6.2336E-04 | 2.3417E-05 |
| 6 | 2.8022E+00 | -1.256E+00 | 3.9915E-01 | -8.781E-02 | 1.2711E-02 | -1.0883E-03 | 4.1706E-05 |
| 7 | -5.6128E+01 | 4.5504E+01 | -2.6175E+01 | 1.0453E+01 | -2.7591E+00 | 4.3336E-01 | -3.0711E-02 |
| 8 | -8.665E+01 | 7.4799E+01 | -4.6085E+01 | 1.975E+01 | -5.5896E+00 | 9.3864E-01 | -7.0794E-02 |
| 9 | -1.6915E+02 | 1.5649E+02 | -1.0422E+02 | 4.8659E+01 | -1.5108E+01 | 2.8004E+00 | -2.3437E-01 |
| 10 | -1.9256E+00 | 1.2469E+00 | -5.5524E-01 | 1.6781E-01 | -3.2903E-02 | 3.7753E-03 | -1.9232E-04 |
| 11 | 1.9917E+00 | -9.3663E-01 | 3.2153E-01 | -7.8061E-02 | 1.2668E-02 | -1.2305E-03 | 5.4008E-05 |
| 12 | -3.0773E-01 | 1.2173E-01 | -3.4334E-02 | 6.7245E-03 | -8.6815E-04 | 6.6374E-05 | -2.2748E-06 |
| 13 | -4.0292E-02 | 1.4624E-02 | -3.6726E-03 | 6.307E-04 | -7.0838E-05 | 4.6951E-06 | -1.3938E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.2 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.856 mm and the patent prints 6.02. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
