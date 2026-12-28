# Miniature camera lens, 6 elements, 4.069 mm, f/2.05

- lens: US9488799B2/example-4
- source: US9488799B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.069
- f_number: 2.05
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.069 mm at
f/2.05, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.80741 | 0.61 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -13.86218 | 0.04 | air | asphere |
| 4 | 5.07267 | 0.262 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 1.96797 | 0.349 | air | asphere |
| 6 | -33.12928 | 0.493 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -6.5732 | 0.379 | air | asphere |
| 8 | -4.00517 | 0.366 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.22009 | 0.079 | air | asphere |
| 10 | -1.13212 | 0.274 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.27687 | 0.437 | air | asphere |
| 12 | -25.41155 | 0.331 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.43138 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3324041 | -4.3748326E-02 | 1.9506392E-01 | -8.5927864E-01 | 2.5378065E+00 | -4.7457177E+00 | 4.7416784E+00 | -3.4609685E-01 |
| 3 | 28.110536 | -1.4029126E-01 | -1.4571337E-01 | -2.2605827E-01 | 7.1619035E+00 | -1.6922557E+01 | 6.2176753E+00 | 2.4195021E+01 |
| 4 | -22.540963 | -3.2598507E-01 | 7.5962432E-02 | 1.462131E+00 | -1.9496957E+00 | 7.7581603E-01 | 1.8900676E-01 | -4.7024942E+00 |
| 5 | -8.2020963 | -8.7730589E-02 | 1.2283845E-01 | 1.7000503E-01 | -9.6272591E-02 | -1.3576672E-01 | -8.1002899E-02 | 8.2194979E-02 |
| 6 | -1925.5152 | -2.0082013E-01 | 5.6753296E-01 | -1.9093983E+00 | 2.9616481E+00 | -8.3119568E-01 | -1.7894815E+00 | -2.8074621E+00 |
| 7 | -95.287262 | -3.1460061E-01 | 7.3903472E-01 | -9.0561998E-01 | -1.4589623E+00 | 4.5613836E+00 | -2.5421689E+00 | -1.9293217E+00 |
| 8 | -372.40561 | -1.0458957E+00 | 2.0763937E+00 | -1.3413463E+00 | 2.5157571E+00 | -1.0954105E+01 | 1.3436305E+01 | 3.6302573E+00 |
| 9 | -0.27626783 | -6.4144828E-01 | 2.5708178E+00 | -1.8811076E+00 | -1.0980265E+00 | -8.8630538E-01 | 5.8418285E+00 | -5.1425961E+00 |
| 10 | -4.0362847 | -4.9967153E-01 | 1.7324348E+00 | 1.5711639E-01 | -5.29994E+00 | 5.4040225E+00 | -1.0860452E+00 | 1.1265298E-01 |
| 11 | -0.87870776 | 3.3038445E-01 | -1.0323002E+00 | 5.7714932E+00 | -1.617127E+01 | 2.3257602E+01 | -1.5936754E+01 | -1.5755908E+00 |
| 12 | -11.243831 | -1.9132917E-01 | 6.2536286E-02 | 4.6985345E-02 | -2.2529905E-02 | -2.494964E-03 | 2.2970497E-03 | 4.1199316E-04 |
| 13 | -6.5944505 | -2.622885E-01 | 2.7355052E-01 | -1.2004066E-01 | 4.7825261E-03 | 2.0605988E-02 | -1.1852466E-02 | 3.5352917E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.747407E+00 | 7.6592953E+00 | -4.2499232E+00 | 6.6708435E-01 | 1.2882481E-01 | 1.7644309E-02 |
| 3 | -3.0387274E+01 | 5.4398341E+00 | 2.5254855E+00 | 1.1728572E+01 | -1.3540016E+01 | 4.0451229E+00 |
| 4 | 1.3747008E+01 | -1.6974639E+01 | 9.3984447E+00 | -1.683994E-01 | -2.6527741E+00 | 1.0769598E+00 |
| 5 | 2.4960161E-01 | -2.4959772E-01 | 2.4724333E-01 | -4.1975026E-01 | 3.1027424E-01 | -7.5548377E-02 |
| 6 | 7.7289565E+00 | -1.3497437E+00 | -3.6396325E+00 | -2.3011891E+00 | 5.3168001E+00 | -1.8850196E+00 |
| 7 | -5.3434718E-01 | 5.3286243E+00 | -3.0904654E+00 | -1.0533288E+00 | 1.2593111E+00 | -2.5186442E-01 |
| 8 | -1.5108949E+01 | -2.1358643E+00 | 1.9988471E+01 | -1.4717887E+01 | 3.5219278E+00 | -5.3404673E-02 |
| 9 | 1.7489238E+00 | -7.1108418E-01 | -2.6210301E-01 | 1.4803163E+00 | -1.1404671E+00 | 2.7339907E-01 |
| 10 | -1.2485118E+00 | 1.8036372E+00 | -2.5492216E+00 | 2.3719674E+00 | -1.0577212E+00 | 1.7591304E-01 |
| 11 | 1.280322E+01 | -1.078795E+01 | 3.9398168E+00 | -3.2596588E-01 | -1.8707504E-01 | 4.1397019E-02 |
| 12 | 3.5565478E-04 | -5.3964838E-04 | 5.4252118E-05 | 6.5954171E-05 | -2.0769867E-05 | 1.8641111E-06 |
| 13 | -1.0385681E-04 | -6.2570033E-04 | 3.6450775E-04 | -1.0070198E-04 | 1.4200688E-05 | -8.19573E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.069 | mm | 0.0163 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.101 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
